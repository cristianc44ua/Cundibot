from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

DEEPSEEK_API_KEY = "sk-ac7a15a344724170ac9bf2bbbfece912"

# memoria simple en RAM (puedes cambiar por DB)
chat_memory = {}

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_id = data.get("user_id", "default")
    message = data.get("message")

    if user_id not in chat_memory:
        chat_memory[user_id] = [
            {"role": "system", "content": "Eres un chatbot inteligente."}
        ]

    chat_memory[user_id].append({
        "role": "user",
        "content": message
    })

    response = requests.post(
        "https://api.deepseek.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {"sk-ac7a15a344724170ac9bf2bbbfece912"}",
            "Content-Type": "application/json"
        },
        json={
            "model": "deepseek-chat",
            "messages": chat_memory[user_id]
        }
    )

    reply = response.json()["choices"][0]["message"]["content"]

    chat_memory[user_id].append({
        "role": "assistant",
        "content": reply
    })

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(port=3000)