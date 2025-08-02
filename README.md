This app was built out of a simple idea: “What can I cook with what I already have?”
ChefAI helps reduce food waste, save time, and even teaches you new recipes in a fun way. It’s designed for real-world use and is open-source, so anyone can contribute.

ChefAI is a simple yet powerful AI-powered recipe generator that helps you cook meals with whatever you have at home. Just upload or capture an image of your vegetables or ingredients, and ChefAI will use AI (like OpenAI or Gemini) to suggest a delicious recipe on the spot.

Whether you’re a beginner in the kitchen or someone who always forgets what’s in the fridge, ChefAI can help you get inspired with minimal effort.

ChefAI combines image input with AI-driven recipe generation. Here's what you can do:

📸 Upload or Capture an Image: Use your webcam or upload a picture of your vegetables.

🧠 Detect Ingredients: (Coming soon!) The app will identify ingredients in the image using a machine learning model.

📋 Generate Recipes: Based on the detected (or manually typed) ingredients, ChefAI will generate a detailed, step-by-step recipe using AI.

🔁 Fallback to Mock Recipe: If your OpenAI quota is exceeded, you’ll still get a mock recipe so the experience doesn’t break.

Problem: "API quota exceeded" error
Fix: You're out of OpenAI credits. You can:

Upgrade your OpenAI plan

Wait for your quota to reset

Switch to Gemini API integration (planned feature)

Problem: openai.ChatCompletion not working
Fix: The OpenAI Python SDK has changed. Use the new syntax with the OpenAI client or install an older version:
