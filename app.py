import openai
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
from utils import classify_food, get_nutrition_info, get_meal_calorie

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"

@app.route("/", methods=["GET", "POST"])
def index():
    result = {}
    food_name = ""
    image_url = ""

    if request.method == "POST":
        file = request.files.get("image")
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(filepath)
            image_url = f"/static/uploads/{filename}"

            try:
                food_name = classify_food(filepath)
                print("Predicted food:", food_name)

                nutrition = get_nutrition_info(food_name)
                if nutrition:
                    result = {
                        "name": food_name,
                        "calories": nutrition.get("calories"),
                        "protein": nutrition.get("protein"),
                        "fat": nutrition.get("fat"),
                        "carbs": nutrition.get("carbs")
                    }
                else:
                    nutrition_estimate = get_meal_calorie(filepath, food_name)
                    result = {
                        "name": food_name,
                        "nutrition": nutrition_estimate
                    }

            except Exception as e:
                print(f"Error processing image: {e}")
                result = {"error": "Unable to process image."}

    return render_template("index.html", result=result, image=image_url)



# @app.route("/", methods=["GET", "POST"])
# def index():
#     result = {}
#     food_name = ""
#     image_url = ""
#
#     if request.method == "POST":
#         file = request.files.get("image")
#         if file:
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
#             file.save(filepath)
#             image_url = f"/static/uploads/{filename}"
#
#             try:
#                 food_name = classify_food(filepath)
#
#                 nutrition = get_nutrition_info(food_name)
#
#                 if not nutrition:
#                     nutrition = get_meal_calorie(filepath)
#                     result = {
#                         "name": food_name,
#                         "calories": nutrition.get("calories"),
#                         "protein": nutrition.get("protein"),
#                         "fat": nutrition.get("fat"),
#                         "carbs": nutrition.get("carbs")
#                     }
#                 elif nutrition:
#                     result = {
#                         "name": food_name,
#                         "calories": nutrition.get("calories"),
#                         "protein": nutrition.get("protein"),
#                         "fat": nutrition.get("fat"),
#                         "carbs": nutrition.get("carbs")
#                     }
#                 else:
#                     result = {"error": "No nutrition info found."}
#
#             except Exception as e:
#                 print("Error processing image:", str(e))
#                 result = {"error": "An error occurred while processing the image."}
#
#     return render_template("index.html", result=result, image=image_url)

#
# @app.route("/", methods=["GET", "POST"])
# def index():
#     result = {}
#     food_name = ""
#     image_url = ""
#
#     if request.method == "POST":
#         file = request.files["image"]
#         if file:
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
#             file.save(filepath)
#             image_url = f"/static/uploads/{filename}"
#             try:
#                 food_name = classify_food(filepath)
#
#                 nutrition = get_nutrition_info(food_name)
#                 if nutrition:
#                     result = {
#                     "name": food_name,
#                     "calories": nutrition.get("calories"),
#                     "protein": nutrition.get("protein"),
#                     "fat": nutrition.get("fat"),
#                     "carbs": nutrition.get("carbs")
#                     }
#             except Exception as e:
#                 food_name = classify_food(filepath)
#                 nutrition2= get_meal_calorie(filepath)
#                 if nutrition2:
#                     result= {
#                     "name": food_name,
#                     "nutrition": nutrition2
#                 }
#                 else:
#                     result = {"error": "No nutrition info found."}
#                     food_name = classify_food(filepath)
#                     print("Predicted food:", food_name)
#
#     return render_template("index.html", result=result, image=image_url)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

