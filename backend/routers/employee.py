from fastapi import APIRouter, HTTPException
from services.employee_service import get_employee

router = APIRouter()

@router.get("/api/v1/tenant/{tenant_id}/employee/{employee_id}")
async def fetch_employee(tenant_id: str, employee_id: str):
    """
    Fetches employee data for a given tenant and employee ID.
    Returns clean JSON the frontend injects into the card.
    """
    employee = await get_employee(employee_id, tenant_id)
    
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail=f"Employee {employee_id} not found for tenant {tenant_id}"
        )
    
    return employee