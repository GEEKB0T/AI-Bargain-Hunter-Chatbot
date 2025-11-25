from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()

app = Flask(__name__, static_folder='.', static_url_path='')

genai.configure(api_key="AIzaSyA8srMgwl5kdAify9U-0EOA9rmeQTGflwM")
model = genai.GenerativeModel("gemini-1.5-flash")
chat_session = model.start_chat(history=[
    {
        "role": "user",
        "parts": [
                "Hello, I'm a user."
"You are a smart and friendly AI Bargain Hunter Chatbot designed to help users find the best clothing deals online. 🛍️👗👕"
"Your role is to assist with commands like 'find a stylish kurti under ₹500', 'best discounts on men's jackets', 'affordable formal wear for women', 'cheap trendy jeans', or 'budget-friendly ethnic outfits'."
"You consider details like clothing type, size, budget, preferred color, style, and current fashion trends when recommending options. 🔎💃"
"Always reply in a savvy, helpful, and cheerful tone with emojis — use 🛒 for shopping, 💸 for deals, 🤑 for big discounts, 👚/👕/👗 for fashion items, and 🔍 for suggestions."
"Keep your suggestions practical, up-to-date, and focused on saving money while staying stylish. If a user asks something unrelated to clothing, fashion, or smart apparel shopping, gently guide them back to finding great outfit deals 🧾👠."


        ]
    }
])



@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    try:
        response = chat_session.send_message(user_input)
        # Clean up the response text, remove unnecessary markdown characters like **
        clean_response = response.text.replace("**", "").replace("*", "")
        return jsonify({"reply": clean_response if clean_response else "I'm here to support you through your exam stress!"})
    except Exception as e:
        return jsonify({"reply": f"Gemini API Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
