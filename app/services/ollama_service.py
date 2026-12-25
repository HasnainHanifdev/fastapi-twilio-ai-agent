import os
import traceback
from openai import AsyncOpenAI

MODEL_NAME = "qwen/qwen-2.5-72b-instruct"

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY"),
)

async def get_ai_response(user_message: str) -> str:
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

    try:
        # Debug: Verify the key is loading (prints first 15 chars)
        api_key = os.environ.get("OPENROUTER_API_KEY")
        print(f"[DEBUG] API Key loaded: {api_key[:15]}...")

        response = await client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
            max_tokens=200,
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        # Print the FULL traceback so we know exactly what failed
        print(f"[ERROR] AI inference failed!")
        print(traceback.format_exc())
        return "Thank you for contacting us. A human dispatcher will call you back shortly."
