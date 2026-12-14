from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from models.schemas import PDFRequest
from services.pdf_service import generate_pdf
from services.tenant_service import get_tenant_for_company
from services.validation_service import find_missing_fields
from jinja2 import Environment, FileSystemLoader
import io
import os

router = APIRouter()

FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../frontend")
)

jinja_env = Environment(loader=FileSystemLoader(FRONTEND_DIR))
# The coop template is also shown in the browser preview, so escape employee data.
coop_env = Environment(loader=FileSystemLoader(FRONTEND_DIR), autoescape=True)

# ── PVC card size (portrait, 54 x 86 mm) ────────────────────────
# Single source of truth for the PDF. Each card (front, back) is exactly
# one page of this size. Applied by services/pdf_service.py.
CARD_WIDTH_MM = 54.0
CARD_HEIGHT_MM = 86.0


async def _resolve_tenant(employee):
    try:
        return await get_tenant_for_company(
            employee.groupofcompany,
            met_see=employee.met_see
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Tenant resolution failed: {str(e)}")


def _render_card(tenant, employee, pdf_mode: bool) -> str:
    if tenant.layout == "coop":
        template = coop_env.get_template("card-template-coop.html")
    else:
        template = jinja_env.get_template("card-template-pdf.html")

    return template.render(
        tenant=tenant,
        employee=employee,
        control_number=employee.id_control_no or "",
        pdf_mode=pdf_mode,
    )


@router.post("/api/v1/preview-card", response_class=HTMLResponse)
async def preview_card(payload: PDFRequest):
    tenant = await _resolve_tenant(payload.employee)
    return HTMLResponse(_render_card(tenant, payload.employee, pdf_mode=False))


@router.post("/api/v1/validate-card")
async def validate_card(payload: PDFRequest):
    """Tells the frontend what is missing, so it can warn BEFORE printing. Never blocks."""
    tenant = await _resolve_tenant(payload.employee)
    missing = find_missing_fields(payload.employee, tenant)
    return {"complete": not missing, "missing": missing}


@router.post("/api/v1/generate-pdf")
async def create_pdf(payload: PDFRequest):

    tenant = await _resolve_tenant(payload.employee)

    # Missing fields do NOT block the PDF. They are reported in the
    # X-Missing-Fields header so the frontend can warn the operator.
    missing = find_missing_fields(payload.employee, tenant)

    control_number = payload.employee.id_control_no or ""

    html_content = _render_card(tenant, payload.employee, pdf_mode=True)

    base_url = f"file:///{FRONTEND_DIR.replace(os.sep, '/')}/"

    try:
        pdf_bytes = await generate_pdf(
            html_content=html_content,
            width_mm=CARD_WIDTH_MM,
            height_mm=CARD_HEIGHT_MM,
            base_url=base_url
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=id-card-{payload.employee.last_name}-{payload.employee.id_number}.pdf",
            "X-Control-Number": control_number,
            "X-Missing-Fields": "|".join(missing),
            "Access-Control-Expose-Headers": "X-Control-Number, X-Missing-Fields"
        }
    )