import json
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

COMPANY_API_URL = os.getenv("COMPANY_API_URL")

ALIASES_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../config/company_aliases.json")
)

def load_aliases() -> dict:
    if os.path.exists(ALIASES_PATH):
        with open(ALIASES_PATH, "r") as f:
            return json.load(f)
    return {}

async def get_company_by_name(company_name: str, met_see: str = None) -> dict:
    print("get_company_by_name CALLED — company_name:", repr(company_name), "| met_see:", repr(met_see))
    aliases = load_aliases()
    resolved_name = aliases.get(company_name, company_name)

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(COMPANY_API_URL)
            response.raise_for_status()
            raw_response = json.loads(response.content.decode('utf-8'))
            companies = raw_response if isinstance(raw_response, list) else raw_response.get("data", [])
            print("COMPANY API RESPONSE COUNT:", len(companies), "| FIRST ITEM KEYS:", list(companies[0].keys()) if companies else "EMPTY")
    except Exception as e:
        raise Exception(f"Failed to reach company API: {str(e)}")

    if met_see:
        print("MET_SEE VALUE:", repr(met_see))
        print("SAMPLE company FIELD VALUES:", [c.get("company") for c in companies[:10]])
        match = next(
            (c for c in companies if c.get("company") == met_see),
            None
        )
        print("MET_SEE MATCH:", match)
        if match:
            return match

    match = next(
        (c for c in companies if c.get("company_name_con_x") == resolved_name),
        None
    )
    if match is None:
        match = next(
            (c for c in companies if c.get("company") == resolved_name),
            None
        )
    return match