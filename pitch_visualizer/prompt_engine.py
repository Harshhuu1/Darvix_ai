from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def enhance_prompt(sentence, style):
    if style == "anime":
        style_instruction = "anime style, vibrant colors, detailed animation, studio ghibli style"
    elif style == "sketch":
        style_instruction = "pencil sketch, black and white, hand-drawn illustration"
    else:
        style_instruction = "ultra-realistic, cinematic lighting, high detail"

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert prompt engineer for AI image generation."
            },
            {
                "role": "user",
                "content": f"""
Convert this sentence into a highly detailed image prompt.

IMPORTANT:
- Use this style: {style_instruction}
- Make it visually rich and descriptive
- Do NOT mention multiple styles

Sentence: {sentence}
"""
            }
        ]
    )

    return response.choices[0].message.content