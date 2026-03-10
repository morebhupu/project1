# src/llm_explainer.py
from google import genai
import time
from src.config import GEMINI_API_KEY, MODEL_NAME
import json

client = genai.Client(api_key=GEMINI_API_KEY)

def get_chatbot_response(user_query, data_context=""):
    start_time = time.time()
    
    prompt = f"""
    You are a Retail Analytics Assistant. Determine if the user wants text or a visualization.
    Data Context: {data_context}
    User Query: {user_query}
    
    CRITICAL: RETURN ONLY A JSON OBJECT. DO NOT ADD MARKDOWN OR TEXT.
    Structure:
    {{
        "type": "bar_chart",
        "content": [{{ "label": "Product A", "value": 100 }}, {{ "label": "Product B", "value": 200 }}],
        "x": "label",
        "y": "value"
    }}
    If it's just a question, use "type": "text".
    """
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    
    # Cleaning the response for any markdown backticks
    clean_response = response.text.replace("```json", "").replace("```", "").strip()
    
    try:
        ans_dict = json.loads(clean_response)
    except Exception:
        # Fallback if AI output is purely text
        ans_dict = {"type": "text", "content": response.text}

    process_time = round(time.time() - start_time, 2)
    return ans_dict, process_time