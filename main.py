import base64
import os
from openai import OpenAI
from PIL import Image
from io import BytesIO
from dotenv import load_dotenv
from prompt import get_prompt

load_dotenv()

client = OpenAI()

img = open("img.png", "rb")
save_path = "results/result-v2.1.png"

prompt = get_prompt("friendly and funny")

# Generate the new image
result = client.images.edit(
    model="gpt-image-1",
    quality="medium",
    image=[img], 
    prompt=prompt,
    output_format="png",
    size="1024x1024",
)

image_base64 = result.data[0].b64_json
image_bytes = base64.b64decode(image_base64)
image = Image.open(BytesIO(image_bytes))

image.save(save_path, format="PNG")