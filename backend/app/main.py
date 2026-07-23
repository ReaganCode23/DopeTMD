from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent / "services"))
# Direct local imports from backend/app/services!
from app.services.Script_Gen import create_random_structures, create_sweep_structures, process_config_files
from app.services.Data2CSV import data_2_csv, sweep_data_2_csv
from app.services.CSV_Analysis import analyze_csv_files, analyze_csv_sweep

app = FastAPI(title="DopeTMD Semiconductor API", version="1.0.0")

# Enable CORS for Vue/Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Base data directories
BASE_DIR = Path(__file__).resolve().parent / "services"

SCRIPTGEN_START = str(BASE_DIR / "Script_Generation" / "PendingConvert")
SCRIPTGEN_END = str(BASE_DIR / "Script_Generation" / "ConvertDone")
DATA2CSV_START = str(BASE_DIR / "DataFile2CSV" / "AutoAddPending")
DATA2CSV_END = str(BASE_DIR / "DataFile2CSV")
CSV_START = str(BASE_DIR / "CSV_Analysis" / "CSV_AnalysisPending")
CSV_END = str(BASE_DIR / "CSV_Analysis" / "CSV_AnalysisDone")

@app.get("/")
def health_check():
    return {"status": "online", "message": "Semiconductor API is running"}


@app.post("/api/generate")
def api_generate():
    try:
        create_random_structures(SCRIPTGEN_START)
        return {"status": "success", "message": f"Files created in {SCRIPTGEN_START}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/process")
def api_process():
    try:
        process_config_files(SCRIPTGEN_START, SCRIPTGEN_END)
        return {"status": "success", "message": "Config files processed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/extract")
def api_extract():
    try:
        data_2_csv(DATA2CSV_START, DATA2CSV_END)
        return {"status": "success", "message": "Data extracted to CSV successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analyze")
def api_analyze():
    try:
        analyze_csv_files(CSV_START, CSV_END)
        return {"status": "success", "message": "CSV analysis completed"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
