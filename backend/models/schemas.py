from pydantic import BaseModel
from typing import Optional

# Emergency contact nested model
class EmergencyContact(BaseModel):
    name: str
    number: str

# Employee data
class EmployeeData(BaseModel):
    id_number: str
    first_name: str
    last_name: str
    middle_initial: Optional[str] = None
    suffix: Optional[str] = None
    position: str
    photo_url: Optional[str] = None
    hr_rec_image: Optional[str] = None
    signature_url: Optional[str] = None  # employee e-signature (coop layout)
    address_line1: str
    address_line2: str
    address_line3: str
    contact_number: Optional[str] = None  # employee's own number (coop layout)
    emergency_contact: EmergencyContact
    groupofcompany: Optional[str] = None
    id_control_no: Optional[str] = None
    contract_end_date: Optional[str] = None
    is_temporary: Optional[bool] = False
    met_see: Optional[str] = None

# Signatory nested model
class Signatory(BaseModel):
    name: str
    title: str
    signature_url: Optional[str] = None

# Tenant assets nested model
class TenantAssets(BaseModel):
    header_logo_url: str
    logo_url: str

# Tenant config — built by backend, never sent by frontend
class TenantConfig(BaseModel):
    display_name: str
    assets: TenantAssets
    signatory: Signatory
    layout: str = "default"  # "default" | "coop"

# PDF request — frontend only sends employee data now
class PDFRequest(BaseModel):
    employee: EmployeeData