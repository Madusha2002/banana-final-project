

from groq import Groq
import os


MODEL_NAME = "llama-3.1-8b-instant"



def generate_ai_precautions(disease_name: str) -> list[str]:
    """
    Generate AI-based precaution tips for banana diseases.
    Returns a LIST of simple bullet-point precautions.
    Advisory only (NOT diagnosis).
    """

    api_key = os.getenv("GROQ_API_KEY")

   
    print("DEBUG GROQ_API_KEY:", "SET" if api_key else "NOT SET")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY not set")

    client = Groq(api_key=api_key)

    prompt = f"""
You are an agriculture extension officer.

Crop: Banana
Disease: {disease_name}

Provide:
- Simple precaution steps for farmers
- Bullet points only
- Easy, non-technical language
- Practical field advice
- No diagnosis
- No medicine dosage
- Do NOT mention AI, models, or predictions
"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful agricultural expert."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4,
            max_tokens=200
        )

        raw_text = response.choices[0].message.content.strip()

       
        precautions = [
            line.strip().lstrip("-•1234567890. ").strip()
            for line in raw_text.split("\n")
            if line.strip()
        ]

       
        if not precautions:
            precautions = ["Consult an agricultural officer for further guidance."]

        return precautions

    except Exception as e:
        print("Groq API error:", e)
        return ["AI precautions are temporarily unavailable."]
