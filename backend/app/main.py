from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import pandas as pd

from .ai_engine import generate_summary
from .email_service import send_email
from .security import validate_email
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Sales Insight Automator API",
    description="Upload sales data and receive AI generated insights",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Sales Insight Automator API is running"}


@app.post("/analyze")
async def analyze_sales(
    file: UploadFile = File(...),
    email: str = Form(...)
):

    if not validate_email(email):
        raise HTTPException(status_code=400, detail="Invalid email")

    if file.filename.endswith(".csv"):
        df = pd.read_csv(file.file)

    elif file.filename.endswith(".xlsx"):
        df = pd.read_excel(file.file)

    else:
        raise HTTPException(status_code=400, detail="Only CSV/XLSX allowed")

    summary = generate_summary(df)

    send_email(email, summary)

    return {
        "status": "success",
        "summary": summary
    }