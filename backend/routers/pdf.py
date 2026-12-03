from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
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

# ── PVC card size (portrait, matches the printer's "CR-80" paper: 54 x 114 mm) ──
# Single source of truth for the PDF page size. Each card (front, back)
# is exactly one page of this size.
CARD_WIDTH_MM = 54.0
CARD_HEIGHT_MM = 114.0


@router.post("/api/v1/generate-pdf")
async def create_pdf(payload: PDFRequest):

    try:
        tenant = await get_tenant_for_company(
            payload.employee.groupofcompany,
            met_see=payload.employee.met_see
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Tenant resolution failed: {str(e)}")

    # PVC cards cannot be corrected after printing, so refuse to generate
    # anything that is incomplete (employee record or company record).
    missing = find_missing_fields(payload.employee, tenant)
    if missing:
        raise HTTPException(
            status_code=422,
            detail={
                "message": "Cannot generate ID card: required information is missing.",
                "missing": missing,
            },
        )

    control_number = payload.employee.id_control_no or ""

    template = jinja_env.get_template("card-template-pdf.html")
    html_content = template.render(
        tenant=tenant,
        employee=payload.employee,
        control_number=control_number,
    )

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
            "Access-Control-Expose-Headers": "X-Control-Number"
        }
    )