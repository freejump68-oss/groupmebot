from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_ID = "0f0ca2bd4d391e6ce4550e05ba"

KEYWORDS = ["job", "shift", "need coverage", "open shift", "who can work"]

@app.route("/api/groupme/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    # safety check
    if not data:
        return "no data", 200

    text = data.get("text", "").lower()

    if text and any(word in text for word in KEYWORDS):
        requests.post(
            "https://api.groupme.com/v3/bots/post",
            json={
                "bot_id": BOT_ID,
                "text": "down"
            }
        )

    return "ok", 200


@app.route("/")
def home():
    return "GroupMe bot is running"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
