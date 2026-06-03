from fastapi import APIRouter, HTTPException
from services.employee_service import get_employee

router = APIRouter()

@router.get("/api/v1/tenant/{tenant_id}/employee/{employee_id}")
async def fetch_employee(tenant_id: str, employee_id: str):
    try:
        employee = await get_employee(employee_id, tenant_id)
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Employee service error: {str(e)}"
        )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail=f"Employee {employee_id} not found."
        )

    return employee