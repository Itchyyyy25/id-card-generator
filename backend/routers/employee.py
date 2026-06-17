from fastapi import APIRouter, HTTPException
from services.employee_service import get_employee
from services.tenant_service import get_tenant_for_company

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

@router.get("/api/v1/tenant/{tenant_id}/resolve-tenant")
async def resolve_tenant(tenant_id: str, company: str, met_see: str = None):
    try:
        tenant = await get_tenant_for_company(company, met_see=met_see)
        return tenant
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))