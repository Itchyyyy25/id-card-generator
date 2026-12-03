from typing import List
from models.schemas import EmployeeData, TenantConfig


def _blank(value) -> bool:
    """True when a value is None, empty, or only whitespace."""
    return value is None or not str(value).strip()


def find_missing_fields(employee: EmployeeData, tenant: TenantConfig) -> List[str]:
    """
    Returns a human-readable list of everything that is normally printed on a
    card but is missing from the employee record or the company record.

    This is used to WARN the operator. It never blocks printing.
    Optional on purpose (never reported): middle initial, suffix, control number.
    """
    missing: List[str] = []

    # ── Employee record ──────────────────────────────────────────
    if _blank(employee.id_number):
        missing.append("Employee number")
    if _blank(employee.first_name):
        missing.append("Employee first name")
    if _blank(employee.last_name):
        missing.append("Employee last name")
    if _blank(employee.position):
        missing.append("Employee position")
    if _blank(employee.hr_rec_image) and _blank(employee.photo_url):
        missing.append("Employee photo")
    if all(
        _blank(line)
        for line in (employee.address_line1, employee.address_line2, employee.address_line3)
    ):
        missing.append("Employee home address")
    if _blank(employee.emergency_contact.name):
        missing.append("Emergency contact name")
    if _blank(employee.emergency_contact.number):
        missing.append("Emergency contact number")
    if employee.is_temporary and _blank(employee.contract_end_date):
        missing.append("Contract end date (needed for temporary ID)")

    # ── Company record ───────────────────────────────────────────
    if _blank(tenant.assets.header_logo_url):
        missing.append("Company header logo")
    if _blank(tenant.assets.logo_url):
        missing.append("Company logo")
    if _blank(tenant.signatory.name):
        missing.append("Authorized signatory name")
    if _blank(tenant.signatory.signature_url):
        missing.append("Authorized signatory e-signature")

    return missing