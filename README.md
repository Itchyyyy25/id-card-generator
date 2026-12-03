# ID Card Generator

An employee ID card generator with a static HTML frontend and a FastAPI backend. The backend retrieves employee and company data, resolves the matching tenant branding, and generates a downloadable PDF.

## Requirements

- Windows 10 or 11
- Python 3.10 or newer
- A modern web browser

## Project structure

- `frontend/` — Static HTML, CSS, JavaScript, fonts, and images
- `backend/` — FastAPI application and API routes
- `backend/services/` — Employee, company, tenant, and PDF services
- `.env` — Local API configuration (not committed)

## Initial setup

Open PowerShell in the project root: `C:\Users\rtjer\id-card-generator`

### 1. Create a virtual environment

```powershell
py -m venv .venv
```

### 2. Activate the virtual environment

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt:

```bat
.venv\Scripts\activate.bat
```

If PowerShell blocks script execution, run this once from a regular PowerShell window:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### 3. Install Python dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r backend\requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root if it does not already exist:

```text
EMPLOYEE_API_URL=https://example.com/employee-api
COMPANY_API_URL=https://example.com/company-api
```

- `EMPLOYEE_API_URL` provides the employee records.
- `COMPANY_API_URL` provides company, logo, header, and signatory data.

Do not commit real API URLs or credentials to the repository.

## Start the backend

Keep the virtual environment activated and run:

```powershell
cd backend
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The backend will be available at:

- API: http://127.0.0.1:8000
- Health check: http://127.0.0.1:8000/health
- Swagger documentation: http://127.0.0.1:8000/docs

## Start the frontend

Open a second terminal, activate the virtual environment, and run the static server:

```powershell
cd C:\Users\rtjer\id-card-generator
.venv\Scripts\Activate.ps1
cd frontend
python -m http.server 5500
```

Open http://localhost:5500/index.html in the browser.

The frontend uses `http://localhost:8000` as the API base URL when served over plain HTTP. HTTPS deployments use the configured production API URL in `frontend/index.html`.

An employee can also be loaded automatically by opening:

```text
http://localhost:5500/index.html?empidno=EMPLOYEE_ID
```

## Stop the application

Press `Ctrl+C` in each terminal. To leave the virtual environment:

```powershell
deactivate
```

## Troubleshooting

### Backend module or import errors

Start the backend from the `backend` directory using the command in the "Start the backend" section.

### Frontend cannot connect to the backend

Verify both servers are running and open the frontend over `http://localhost:5500`, not by opening `index.html` directly from the filesystem.

### Employee or tenant data is unavailable

Check that `.env` contains valid `EMPLOYEE_API_URL` and `COMPANY_API_URL` values and that the APIs are reachable from the network.

### PDF generation fails

Confirm that the backend dependencies installed successfully and that assets referenced by the card templates exist under `frontend/assets`.