from fastapi import FastAPI, Request
import os
import requests

app = FastAPI()

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH = os.getenv("TWILIO_AUTH")

def style_reply(message):
    text = message.lower().strip()

    if "what you doing" in text or "wyd" in text:
        return "nothing just some studying and work"
    if "wyd tonight" in text:
        return "no plans as of now , you want to do something?"
    if "are you free" in text:
        return "ummm maybe, what you wanna do"
    if "voice" in text or "audio" in text:
        return "oooh"
    if "argue" in text or "problem" in text:
        return "oooh i think you might be right"
    if "annoy" in text or "angry" in text:
        return "ok"

    return message

@app.post("/webhook")
async def whatsapp_webhook(request: Request):
    data = await request.json()
    try:
        message = data['entry'][0]['changes'][0]['value']['messages'][0]
        msg_from = message['from']
        msg_body = message['text']['body']

        reply = style_reply(msg_body)

        url = f"https://api.twilio.com/2010-04-01/Accounts/{TWILIO_SID}/Messages.json"
        payload = {
            "To": f"whatsapp:{msg_from}",
            "From": "whatsapp:+14155238886",
            "Body": reply
        }

        requests.post(url, data=payload, auth=(TWILIO_SID, TWILIO_AUTH))

    except:
        pass

    return "ok"
