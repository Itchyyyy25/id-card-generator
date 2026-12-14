import os
import json
import re
from models.schemas import TenantConfig, TenantAssets, Signatory
from services.company_service import get_company_by_name

CONFIG_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../config")
)

COOP_COMPANY_NAME = "MATRIX LABOR SERVICE COOPERATIVE"

def normalize_company_name(name) -> str:
    return " ".join(str(name or "").split()).casefold()

def resolve_layout(*company_names) -> str:
    target = normalize_company_name(COOP_COMPANY_NAME)
    if any(normalize_company_name(n) == target for n in company_names):
        return "coop"
    return "default"

def load_local_configs() -> list:
    configs = []
    for filename in os.listdir(CONFIG_DIR):
        if filename.endswith(".json"):
            with open(os.path.join(CONFIG_DIR, filename), "r", encoding="utf-8") as f:
                configs.append(json.load(f))
    return configs

def fix_url(url: str) -> str:
    if not url:
        return ""
    url = url.replace('\\/', '/')
    url = url.replace('https:://', 'https://')
    if url.startswith('/'):
        url = 'https://cmiitdept.com' + url
    return url

async def get_tenant_for_company(company_name: str, met_see: str = None) -> TenantConfig:
    company_data = await get_company_by_name(company_name, met_see=met_see)
    
    if not company_data:
        raise Exception(f"Company not found in API: {company_name}")

    return TenantConfig(
        display_name=company_data.get("company_name_con_x") or "",
        assets=TenantAssets(
            header_logo_url=fix_url(company_data.get("header") or ""),
            logo_url=fix_url(company_data.get("company_id_logo") or "")
        ),
        signatory=Signatory(
            name=company_data.get("signatory") or "",
            title="Authorized Signatory",
            signature_url=fix_url(company_data.get("signatory_esig") or "")
        ),
        layout=resolve_layout(
            company_name,
            company_data.get("company_name_con_x"),
            company_data.get("company"),
        )
    )