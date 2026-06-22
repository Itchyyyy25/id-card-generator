import asyncio
# asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import employee, pdf

app = FastAPI(title="ID Card CMS API")

# CORS — allows your frontend to call the backend
# In production, replace "*" with your actual frontend domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Register routers
app.include_router(employee.router)
app.include_router(pdf.router)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "ID Card CMS"}