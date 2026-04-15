from openai import OpenAI
import os
from dotenv import load_dotenv
import base64
import time

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_image(prompt):
    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_base64 = result.data[0].b64_json

    image_bytes = base64.b64decode(image_base64)

    file_path = f"static/images/output_{int(time.time())}.png"
    with open(file_path, "wb") as f:
        f.write(image_bytes)

    return "/" + file_path