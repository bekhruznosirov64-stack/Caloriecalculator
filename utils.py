import openai
from transformers import ViTFeatureExtractor, ViTForImageClassification
from PIL import Image
import torch
import requests
import base64
import io


feature_extractor = ViTFeatureExtractor.from_pretrained('google/vit-base-patch16-224')
model = ViTForImageClassification.from_pretrained('google/vit-base-patch16-224')
labels = model.config.id2label

openai.api_key = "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"
openai.api_base = "https://api.groq.com/openai/v1"

GEMINI_API_KEY = "AIzaSyBzz3oxpnhO2ii67d4vU0BEEeI1AidRcu0"


# def get_meal_calorie(image_path):
#     try:
#         with Image.open(image_path) as img:
#             buffered = io.BytesIO()
#             img.save(buffered, format="JPEG")
#             img_bytes = buffered.getvalue()
#             base64_image = base64.b64encode(img_bytes).decode("utf-8")
#
#         prompt = (
#             "Estimate the nutrition facts of the meal in this image. "
#             "Return the result in the following format:\n"
#             "Calories: <number> kcal\n"
#             "Protein: <number> g\n"
#             "Fat: <number> g\n"
#             "Carbs: <number> g"
#         )
#
#         response = openai.ChatCompletion.create(
#             model="gpt-4o",
#             messages=[
#                 {"role": "system", "content": "You are a helpful dietitian."},
#                 {
#                     "role": "user",
#                     "content": [
#                         {"type": "text", "text": prompt},
#                         {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
#                     ]
#                 }
#             ],
#             max_tokens=500
#         )
#
#         reply = response.choices[0].message.content
#         return reply
#
#     except Exception as e:
#         return None
#

def classify_food(image_path):
    image = Image.open(image_path).convert('RGB')
    inputs = feature_extractor(images=image, return_tensors="pt")
    with torch.no_grad():
        logits = model(**inputs).logits
    predicted_class_idx = logits.argmax(-1).item()
    label = labels[predicted_class_idx]
    return label



def get_meal_calorie(image_path, food_name="unknown meal"):
    # Convert image to base64
    with Image.open(image_path) as img:
        buffered = io.BytesIO()
        img.save(buffered, format="JPEG")
        img_bytes = buffered.getvalue()
        base64_image = base64.b64encode(img_bytes).decode("utf-8")

    prompt = f"Estimate the calories, protein, fat, and carbs in this meal. Name of the meal is {food_name}."

    gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"

    try:
        response = requests.post(
            gemini_url,
            json={
                "contents": [
                    {
                        "parts": [
                            {"text": "You are a helpful dietitian."},
                            {"text": prompt},
                            {
                                "inline_data": {
                                    "mime_type": "image/jpeg",
                                    "data": base64_image
                                }
                            }
                        ]
                    }
                ]
            }
        )
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"Error: {e}"

# def get_meal_calorie(image_path, food_name="unknown meal"):
#     with Image.open(image_path) as img:
#         buffered = io.BytesIO()
#         img.save(buffered, format="JPEG")
#         img_bytes = buffered.getvalue()
#         base64_image = base64.b64encode(img_bytes).decode("utf-8")
#
#     prompt = f"Estimate the calories, protein, fat, and carbs in this meal. Name of the meal is {food_name}."
#     gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"
#
#     try:
#         response =  requests.post(
#             gemini_url,
#             json={
#                 "contents": [
#                     {
#                         "parts": [
#                             {"text": "You are a helpful dietitian."},
#                             {"text": prompt}
#                         ]
#                     }
#                 ]
#             }
#         )
#         response.raise_for_status()
#         data = response.json()
#         return data["candidates"][0]["content"]["parts"][0]["text"]
#     except Exception as e:
#         return f"Error: {e}"

#
# def get_meal_calorie(image_path):
#
#     with Image.open(image_path) as img:
#         buffered = io.BytesIO()
#         img.save(buffered, format="JPEG")
#         img_bytes = buffered.getvalue()
#         base64_image = base64.b64encode(img_bytes).decode("utf-8")
#
#     prompt = "Estimate the calories, protein, fat, and carbs in this meal, name of the meal is { food_name }."
#
#     try:
#         response = openai.ChatCompletion.create(
#             model="llama-3.1-8b-instant",
#             messages=[
#                 {"role": "system", "content": "You are a helpful dietitian."},
#                 {
#                     "role": "user",
#                     "content": [
#                         {"type": "text", "text": prompt},
#                         {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
#                     ]
#                 }
#             ],
#             max_tokens=500
#         )
#         return response.choices.message.content
#     except Exception as e:
#         return f"Error: {e}"


# def get_nutrition_info(food_name):
#     api_key = "JtmDF7sxbgBzy0dtR8y7SA==kUdPf0Pc0kSpEUN7"
#     url = f"https://api.calorieninjas.com/v1/nutrition?query={food_name}"
#     headers = {'X-Api-Key': api_key}
#     response = requests.get(url, headers=headers)
#     if response.status_code == 200:
#         items = response.json()["items"]
#         if items:
#             return items[0]
#     return None
#
# def get_nutrition_info(food_name):
#     api_key = "JtmDF7sxbgBzy0dtR8y7SA==kUdPf0Pc0kSpEUN7"
#     headers = {'X-Api-Key': api_key}
#
#     first_food = food_name.split(",")[0].strip().lower()
#
#     url = f"https://api.calorieninjas.com/v1/nutrition?query={first_food}"
#     response = requests.get(url, headers=headers)
#
#     if response.status_code == 200:
#         items = response.json().get("items", [])
#         if items:
#             return items[0]
#     return None

def get_nutrition_info(food_name):
    api_key = "4ccfcc6cbb27466e869160e22d38c4e3"
    url = f"https://api.spoonacular.com/recipes/guessNutrition?title={food_name}&apiKey={api_key}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(data)
        return {
            "calories": data["calories"]["value"],
            "fat": data["fat"]["value"],
            "protein": data["protein"]["value"],
            "carbs": data["carbs"]["value"]
        }
    return None
