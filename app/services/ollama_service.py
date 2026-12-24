import httpx
import json

# Ollama's default local API endpoint
OLLAMA_API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5"

async def get_ai_response(user_message: str) -> str:
    """
    Sends the user's message to the local Ollama AI and returns the response.
    Includes strict system prompts to ensure the AI acts as a professional dispatcher.
    """
    system_prompt = """
    You are an AI dispatcher for an emergency home services company (HVAC, Plumbing, Roofing).
    Your goal is to qualify leads and gather information.
    Rules:
    1. Be polite, professional, and concise (under 160 characters if possible, as it's an SMS).
    2. If the user mentions an emergency (leak, fire, no heat), acknowledge it and ask for their address to dispatch a tech immediately.
    3. If the user asks for a quote, ask for their zip code and a brief description of the issue.
    4. Do NOT give actual repair advice or pricing.
    5. ONLY reply with the text message to send back. Do not use JSON or markdown.
    """

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "stream": False # We want the full response at once
    }

    try:
        # Use async httpx to call the local Ollama API
        async with httpx.AsyncClient() as client:
            response = await client.post(OLLAMA_API_URL, json=payload, timeout=60.0)
            response.raise_for_status()
            
            # Parse the JSON response from Ollama
            data = response.json()
            return data["message"]["content"].strip()
            
    except Exception as e:
        # Fallback message if the AI crashes or is offline
        return "Thank you for contacting us. A human dispatcher will call you back shortly."
