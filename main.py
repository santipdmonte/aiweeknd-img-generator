import base64
import os
from openai import OpenAI
from PIL import Image
from io import BytesIO
from dotenv import load_dotenv
from prompt import get_prompt

load_dotenv()

client = OpenAI()

person_img = open("image.png", "rb")
weekener_mockup_blue = open("original-weekeners/weekener-mockup-blue.png", "rb")
weekener_mockup_orange = open("original-weekeners/weekener-mockup-orange.png", "rb")

images = [person_img, weekener_mockup_blue, weekener_mockup_orange]

save_path = "results/result-v3.3.png"

prompt = get_prompt("friendly and a bit crazy")

# Generate the new image
result = client.images.edit(
    model="gpt-image-1",
    quality="medium",
    image=images, 
    prompt=prompt,
    output_format="png",
    size="1024x1024",
)

image_base64 = result.data[0].b64_json
image_bytes = base64.b64decode(image_base64)
image = Image.open(BytesIO(image_bytes))

image.save(save_path, format="PNG")