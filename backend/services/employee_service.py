import json
import os
import httpx
from dotenv import load_dotenv
from models.schemas import EmployeeData, EmergencyContact
from datetime import datetime

load_dotenv()

EMPLOYEE_API_URL = os.getenv("EMPLOYEE_API_URL")

def format_contract_date(date_str: str) -> str:
    if not date_str:
        return None
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime("%B %d, %Y").upper()
    except ValueError:
        return date_str

def normalize_employee(raw: dict) -> EmployeeData:
    estatus = raw.get("estatus") or ""
    is_temporary = estatus in ["FIXED TERM", "SHORT TERM"]
    contract_end_date = format_contract_date(raw.get("short_term_enddate")) if is_temporary else None
    middle_name = raw.get("emiddlename") or ""
    middle_initial = middle_name[0] if middle_name else None
    address_line3 = f"{raw.get('ecurtown') or ''} {raw.get('ecurprov') or ''}".strip()

    return EmployeeData(
        id_number=str(raw["empidno"]),
        first_name=raw.get("efirstname") or "",
        last_name=raw.get("elastname") or "",
        middle_initial=middle_initial,
        suffix=raw.get("eothername") or None,
        position=raw.get("eposition") or "",
        photo_url=None,
        hr_rec_image=raw.get("hr_rec_image") or None,
        is_temporary=is_temporary,
        contract_end_date=contract_end_date,
        groupofcompany=raw.get("groupofcompany") or "",
        id_control_no=raw.get("id_control_no") or None,
        address_line1=raw.get("ecurlotno") or "",
        address_line2=raw.get("ecurbrgy") or "",
        address_line3=address_line3,
        emergency_contact=EmergencyContact(
            name=raw.get("eincasename") or "",
            number=raw.get("eincasetel") or ""
        ),
        met_see=raw.get("met_see") or None,
    )


async def get_employee(employee_id: str, tenant_id: str) -> EmployeeData:
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = client and await client.get(EMPLOYEE_API_URL)
            response.raise_for_status()
            raw_response = json.loads(response.content.decode('latin-1'))
            all_employees = raw_response.get("data", [])
    except httpx.TimeoutException:
        raise Exception("Employee API timed out. Please try again.")
    except httpx.HTTPStatusError as e:
        raise Exception(f"Employee API returned an error: {e.response.status_code}")
    except Exception as e:
        raise Exception(f"Failed to reach employee API: {str(e)}")

    match = next(
        (emp for emp in all_employees if str(emp.get("empidno")) == str(employee_id)),
        None
    )

    if match is None:
        return None

    return normalize_employee(match)