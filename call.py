import os

from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()


def place_outbound_call(phone_number: str, voice_webhook_url: str | None = None, from_number: str | None = None, simulate: bool = False) -> dict:
    if simulate or os.getenv("SIMULATE_MODE", "false").lower() in {"1", "true", "yes", "on"}:
        return {
            "status": "simulated",
            "message": f"Simulated outbound call to {phone_number}.",
            "webhook_url": voice_webhook_url or os.getenv("VOICE_WEBHOOK_URL", "http://localhost:5000/voice"),
        }

    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = from_number or os.getenv("TWILIO_FROM_NUMBER")

    if not account_sid or not auth_token or not from_number:
        raise ValueError("Missing Twilio credentials. Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_FROM_NUMBER.")

    client = Client(account_sid, auth_token)
    call = client.calls.create(
        to=phone_number,
        from_=from_number,
        url=voice_webhook_url or os.getenv("VOICE_WEBHOOK_URL", "http://localhost:5000/voice"),
    )

    return {
        "status": "queued",
        "sid": call.sid,
        "to": phone_number,
        "from": from_number,
    }
if __name__ == "__main__":
    result = place_outbound_call(
        phone_number="+91 9177853356",
        simulate=False
    )

    print(result)

