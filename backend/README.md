# Backend

## Run locally on Windows

Python 3.10 or newer is required.

From the repository root, copy `.env.example` to `.env` and set `DATABASE_URL` and `SECRET_KEY` to local values. The root `.env` is ignored by Git and must not be committed. Environment variables can also provide these settings.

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

The application settings are available from `app.core.config` as `settings`, or through the cached `get_settings()` function. The required `DATABASE_URL` and `SECRET_KEY` values are validated when the backend starts.
