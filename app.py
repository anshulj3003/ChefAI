import streamlit as st
import cv2
import base64
import tempfile
import os
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image as keras_image

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load model once
model = MobileNetV2(weights="imagenet")

# Vegetable keywords (expandable)
vegetable_keywords = ["broccoli", "cabbage", "carrot", "zucchini", "cucumber", "tomato", "onion", "garlic", "pepper", "cauliflower", "lettuce", "spinach", "potato"]

def identify_vegetables(img_bytes):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_file:
            temp_file.write(img_bytes)
            temp_path = temp_file.name

        img = keras_image.load_img(temp_path, target_size=(224, 224))
        x = keras_image.img_to_array(img)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)

        preds = model.predict(x)
        decoded = decode_predictions(preds, top=5)[0]
        ingredients = [label for (_, label, _) in decoded if any(veg in label.lower() for veg in vegetable_keywords)]
        return ", ".join(ingredients) if ingredients else "vegetables"
    except Exception as e:
        st.error(f"Error in vegetable identification: {e}")
        return ""

def main():
    st.title("👨‍🍳 ChefAI – Smart Recipe Suggester")

    st.markdown("Upload or capture an image of vegetables, then get a recipe using AI!")

    option = st.radio("Choose input method:", ("Upload Image", "Capture from Webcam"))

    image = None

    if option == "Upload Image":
        uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
        if uploaded:
            file_bytes = uploaded.read()
            st.image(file_bytes, caption="Uploaded Image", use_column_width=True)
            image = file_bytes

    elif option == "Capture from Webcam":
        if st.button("Open Camera"):
            try:
                cap = cv2.VideoCapture(0)
                if not cap.isOpened():
                    st.error("Camera could not be opened.")
                    return

                st.warning("Press 'c' to capture an image in the camera window, then close it manually.")
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    cv2.imshow("Camera", frame)
                    key = cv2.waitKey(1) & 0xFF
                    if key == ord('c'):
                        _, buffer = cv2.imencode('.jpg', frame)
                        image = buffer.tobytes()
                        st.image(image, caption="Captured Image", use_column_width=True)
                        break
                cap.release()
                cv2.destroyAllWindows()
            except Exception as e:
                st.error(f"Camera error: {e}")

    # Step 1: Identify vegetables
    detected_ingredients = identify_vegetables(image) if image else ""

    # Step 2: Show and allow edit
    ingredients = st.text_input("Detected Ingredients (editable)", detected_ingredients)

    # Step 3: Generate recipe
    if st.button("Generate Recipe") and ingredients:
        with st.spinner("Generating recipe..."):
            try:
                prompt = f"Suggest a detailed recipe using these ingredients: {ingredients}. Include ingredients list and step-by-step instructions."
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
                recipe = response.choices[0].message.content
                st.success("Recipe Generated!")
                st.markdown(recipe)
            except Exception as e:
                st.error(f"Failed to generate recipe: {str(e)}")

if __name__ == "__main__":
    main()
