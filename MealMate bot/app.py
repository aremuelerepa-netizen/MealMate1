from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)

# Initialize Groq client
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message")
        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        # Send the user message to Groq
        response = client.responses.create(
            model="openai/gpt-oss-20b",
            input=f"You are MealMate, a helpful AI assistant for food vendors. Respond to the user: {user_message}"
        )

        # Get AI output
        ai_message = response.output_text or "Sorry, I could not generate a response."

        return jsonify({"message": ai_message})

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
