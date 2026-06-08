from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from models.schemas import PDFRequest
from services.pdf_service import generate_pdf
from services.tenant_service import get_tenant_for_company
from datetime import datetime
from jinja2 import Environment, FileSystemLoader
import io
import os

router = APIRouter()

FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../frontend")
)

jinja_env = Environment(loader=FileSystemLoader(FRONTEND_DIR))

@router.post("/api/v1/tenant/{tenant_id}/generate-pdf")
async def create_pdf(tenant_id: str, payload: PDFRequest):

    try:
        tenant = await get_tenant_for_company(payload.employee.groupofcompany)
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Tenant resolution failed: {str(e)}")

    control_number = f"{datetime.now().strftime('%m%d%Y%H%M%S')}{datetime.now().microsecond // 1000:03d}"

    template = jinja_env.get_template("card-template-pdf.html")
    html_content = template.render(
        tenant=tenant,
        employee=payload.employee,
        control_number=control_number
    )

    base_url = f"file:///{FRONTEND_DIR.replace(os.sep, '/')}/"

    try:
        pdf_bytes = await generate_pdf(
            html_content=html_content,
            width_mm=133.6,
            height_mm=102.4,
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