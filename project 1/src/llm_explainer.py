from google import genai
from src.config import GEMINI_API_KEY

# New SDK initialization
client = genai.Client(api_key="AIzaSyBJbj_uJ8v7I_lhm6O_GhcJRVJuDlSAxlc")

def explain(transaction):
    prompt = f"""
    You are a fraud detection expert.
    Explain why this transaction is suspicious:
    {transaction}
    Give 3 short bullet points.
    """

    # New SDK syntax for generating content
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite", # Latest efficient free-tier model
        contents=prompt
    )
    return response.text