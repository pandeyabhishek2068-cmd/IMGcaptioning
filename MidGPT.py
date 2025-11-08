from config import AP_API_KEY as key
import time
import random
import requests
from PIL import Image


MODEL_ID = "nlpconnect/vit-gpt2-image-captioning"
API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"

desc = [
    "trash", "upload a better image", "I can generate better", 
    "just give up", "how can YOU not understand that", "get yo IQ higher bud"
]
img = "./image.png"

headers = {
    "Authorization": f"Bearer {key}"
}

def captioning():
    try:
        with open(img, "rb") as f:
            image_bytes = f.read()

        response = requests.post(API_URL, headers=headers, data=image_bytes)
        result = response.json()

        caption = result[0].get("generated_text", "No caption found")
        print(f"\n🧠 Caption: {caption}")

    except Exception as e:
        print(f"❌ ERROR: {e}")

def descs():
    print(f"I see, the image path is {img}")
    for i in range(5):
        time.sleep(1)
        prompt = random.choice(desc)
        print(prompt)
    time.sleep(1)
    print("\nBut still, I will generate a description as I am such a nice AI 😇")

if __name__ == "__main__":
    descs()
    captioning()
