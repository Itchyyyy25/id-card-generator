from models.schemas import EmployeeData, EmergencyContact
import httpx

# ── MOCK DATA ─────────────────────────────────────────────────
# Replace this function body with a real API call in Phase 2
MOCK_EMPLOYEES = {
    "11916816": {
        "id_number": "11916816",
        "first_name": "ISIDRO",
        "last_name": "UDANI",
        "middle_initial": "A",
        "suffix": "JR.",
        "position": "JANITOR",
        "photo_url": None,
        "address_line1": "BLOCK 3 LOT 9",
        "address_line2": "PINAGSAMA PHASE 2 VILLAGE",
        "address_line3": "TAGUIG CITY",
        "emergency_contact": {
            "name": "JAYSON AUSTRIA",
            "number": "09935266251"
        }
    }
}

async def get_employee(employee_id: str, tenant_id: str) -> EmployeeData:
    """
    Phase 1: returns mock data.
    Phase 2: replace with httpx call to external API.
    
    Example Phase 2 replacement:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{EXTERNAL_API_URL}/employees/{employee_id}",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        raw = response.json()
        return normalize_employee(raw)
    """
    
    if employee_id not in MOCK_EMPLOYEES:
        return None
    
    data = MOCK_EMPLOYEES[employee_id]
    return EmployeeData(
        id_number=data["id_number"],
        first_name=data["first_name"],
        last_name=data["last_name"],
        middle_initial=data.get("middle_initial"),
        suffix=data.get("suffix"),
        position=data["position"],
        photo_url=data["photo_url"],
        address_line1=data["address_line1"],
        address_line2=data["address_line2"],
        address_line3=data["address_line3"],
        emergency_contact=EmergencyContact(
            name=data["emergency_contact"]["name"],
            number=data["emergency_contact"]["number"]
        )
    )