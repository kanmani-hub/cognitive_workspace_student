# Backend

## Run locally on Windows

Python 3.10 or newer is required.

From this `backend/` directory, create and activate a virtual environment, then install the development dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements/development.txt
```

Start the API with Uvicorn:

```powershell
python -m uvicorn app.main:app --reload
```

The health endpoint is at <http://127.0.0.1:8000/health>. Interactive API documentation is at <http://127.0.0.1:8000/docs>.

The application reads optional settings from the project root `.env` file. Start Uvicorn from `backend/` so that file is found. Defaults work without a `.env` file.
