import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_summary(df):

    preview = df.head(20).to_string()

    prompt = f"""
    You are a business data analyst.

    Analyze the following sales dataset preview and generate a short executive summary.

    Dataset:
    {preview}

    Provide:
    - Key insights
    - Trends
    - Recommendations
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception:
        return "AI summary could not be generated."