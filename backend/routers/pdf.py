from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from models.schemas import PDFRequest
from services.pdf_service import generate_pdf
import json
import io

router = APIRouter()

# The card template HTML — loaded once
# In Phase 2 this becomes a proper template engine
CARD_TEMPLATE = open("../frontend/card-template.html", "r", encoding="utf-8").read()

@router.post("/api/v1/tenant/{tenant_id}/generate-pdf")
async def create_pdf(tenant_id: str, payload: PDFRequest):
    """
    Receives employee + tenant data from frontend.
    Injects data into the HTML template.
    Returns a PDF binary stream — never written to disk.
    """
    
    # Build a self-contained HTML with embedded state
    # Playwright will run renderer.js which injects the data
    state_script = f"""
    <script>
        const appState = {{
            tenant: {json.dumps(payload.tenant.dict())},
            employee: {json.dumps(payload.employee.dict())},
            ui: {{ active_side: "front", is_loading: false, pdf_generating: true }}
        }};
    </script>
    """
    
    # Inject the state script into the HTML before renderer.js loads
    html_with_state = CARD_TEMPLATE.replace(
        '<script src="js/state.js"></script>',
        state_script
    )
    
    try:
        pdf_bytes = await generate_pdf(
            html_content=html_with_state,
            width_mm=payload.tenant.dict().get("dimensions", {}).get("width_mm", 53.98),
            height_mm=payload.tenant.dict().get("dimensions", {}).get("height_mm", 85.60)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")
    
    # Stream binary directly to client — never touches disk
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=id-card.pdf"
        }
    )