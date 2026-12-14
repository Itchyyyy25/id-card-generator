import os
from typing import List
from models.schemas import EmployeeData, TenantConfig


COOP_ASSET_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../frontend/assets/images/coop")
)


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
    if tenant.layout == "coop":
        # Header, logo and signatory name are fixed on the coop card.
        if _blank(employee.signature_url):
            missing.append("Employee signature")
        if _blank(employee.contact_number):
            missing.append("Employee contact number")
        if _blank(tenant.signatory.name):
            missing.append("Authorized signatory name")
        if _blank(tenant.signatory.signature_url):
            missing.append("Authorized signatory e-signature")
        # WeasyPrint skips a missing image silently, so check the files here.
        for filename in ("front_bg.png", "back_watermark.png"):
            if not os.path.isfile(os.path.join(COOP_ASSET_DIR, filename)):
                missing.append(f"Card image file {filename}")
    else:
        if _blank(tenant.assets.header_logo_url):
            missing.append("Company header logo")
        if _blank(tenant.assets.logo_url):
            missing.append("Company logo")
        if _blank(tenant.signatory.name):
            missing.append("Authorized signatory name")
        if _blank(tenant.signatory.signature_url):
            missing.append("Authorized signatory e-signature")

    return missing