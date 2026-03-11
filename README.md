# Sales Insight Automator

AI-powered system that converts raw CSV/Excel sales data into executive summaries and sends them via email.

## Architecture

Frontend: React (Vite)
Backend: FastAPI
AI Engine: Google Gemini
Email: SMTP
Deployment: Vercel + Render

## Features

- Upload CSV / Excel sales data
- AI generates executive summary
- Email delivery to leadership
- Swagger API documentation
- Container-ready backend

## Running Locally

1. Clone repository

git clone <repo-url>

2. Backend

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

3. Frontend

cd frontend
npm install
npm run dev

## Security

- Environment variables for secrets
- CORS protection
- File upload validation
- SMTP authentication

## API Docs

Available at:

/docs