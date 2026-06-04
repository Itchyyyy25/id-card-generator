import json
import os
import httpx
from dotenv import load_dotenv

load_dotenv()


COMPANY_API_URL = os.getenv("COMPANY_API_URL")

async def get_company_by_name(company_name: str) -> dict:
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(COMPANY_API_URL)
            response.raise_for_status()
            raw_response = json.loads(response.content.decode('utf-8'))
            companies = raw_response if isinstance(raw_response, list) else raw_response.get("data", [])
            print("TOTAL COMPANIES:", len(companies))
            print("LOOKING FOR:", company_name)
            print("SAMPLE company_name_con_x VALUES:", [c.get("company_name_con_x") for c in companies[:5]])
    except Exception as e:
        raise Exception(f"Failed to reach company API: {str(e)}")

    match = next(
        (c for c in companies if c.get("company_name_con_x") == company_name),
        None
    )
    print("MATCH FOUND:", match)
    return match