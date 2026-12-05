import os
from flask import Flask, jsonify, redirect, request, send_from_directory
from dotenv import load_dotenv
from twilio.twiml.voice_response import VoiceResponse

from booking_system import BookingSystem
from call import place_outbound_call
from course_booking import build_demo_booking

load_dotenv()

app = Flask(__name__, static_folder="static")
app.config["JSON_SORT_KEYS"] = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOKINGS_PATH = os.path.join(BASE_DIR, "student_bookings.json")
booking_system = BookingSystem(BOOKINGS_PATH)
conversation_states = {}


def get_state(call_sid: str) -> dict:
    if call_sid not in conversation_states:
        conversation_states[call_sid] = {"stage": "intro"}
    return conversation_states[call_sid]


def build_voice_response(call_sid: str, phone_number: str, digits: str = "") -> str:
    state = get_state(call_sid)
    response = VoiceResponse()

    if state.get("stage") == "confirm":
        if digits == "1":
            booking = booking_system.add_booking(
                build_demo_booking(phone_number, course_name="AI Sales Accelerator")
            )
            state["stage"] = "complete"
            state["booking_id"] = booking["id"]
            response.say(
                "Thanks! Your free demo is booked. A specialist will contact you shortly.",
                voice="Polly.Joanna",
            )
            response.hangup()
            return str(response)

        if digits == "2":
            state["stage"] = "complete"
            response.say("No problem. We will leave your details for later.", voice="Polly.Joanna")
            response.hangup()
            return str(response)

    if digits == "2":
        response.say(
            "Here is a quick course snapshot: our AI sales accelerator helps teams generate more qualified conversations.",
            voice="Polly.Joanna",
        )
        response.hangup()
        return str(response)

    if digits == "1":
        state["stage"] = "confirm"
        response.say(
            "Excellent. I can book a free demo for you. Press 1 to confirm, or press 2 to skip.",
            voice="Polly.Joanna",
        )
        gather = response.gather(action="/process", num_digits=1, timeout=5)
        gather.say("Press 1 to confirm, or 2 to skip.")
        return str(response)

    response.say(
        "Hello! This is BrightPath AI Sales. Press 1 to book a free demo, or press 2 to hear a quick course overview.",
        voice="Polly.Joanna",
    )
    gather = response.gather(action="/process", num_digits=1, timeout=5)
    gather.say("Press 1 to book a free demo, or 2 to hear a quick course overview.")
    return str(response)


@app.route("/")
def index():
    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/static/<path:filename>")
def serve_static(filename: str):
    return send_from_directory(os.path.join(BASE_DIR, "static"), filename)


@app.route("/voice", methods=["GET", "POST"])
def voice():
    call_sid = request.values.get("CallSid") or "demo-call"
    phone_number = request.values.get("phone_number") or request.values.get("From", "unknown")
    digits = request.values.get("Digits", "")
    return build_voice_response(call_sid, phone_number, digits)


@app.route("/process", methods=["GET", "POST"])
def process():
    call_sid = request.values.get("CallSid") or "demo-call"
    phone_number = request.values.get("phone_number") or request.values.get("From", "unknown")
    digits = request.values.get("Digits", "")
    return build_voice_response(call_sid, phone_number, digits)


@app.route("/trigger_call", methods=["POST"])
def trigger_call():
    payload = request.get_json(silent=True) or {}
    phone_number = (payload.get("phone_number") or "").strip()

    if not phone_number:
        return jsonify({"ok": False, "message": "Phone number is required."}), 400

    simulate = os.getenv("SIMULATE_MODE", "false").lower() in {"1", "true", "yes", "on"}
    voice_webhook_url = os.getenv("VOICE_WEBHOOK_URL", "http://localhost:5000/voice")

    result = place_outbound_call(
        phone_number=phone_number,
        voice_webhook_url=voice_webhook_url,
        from_number=os.getenv("TWILIO_FROM_NUMBER"),
        simulate=simulate,
    )

    return jsonify({"ok": True, "simulated": simulate, "result": result})


@app.route("/bookings", methods=["GET"])
def bookings():
    return jsonify(booking_system.list_bookings())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
