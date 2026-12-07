<<<<<<< HEAD
# AI Sales Call Simulator

A small Flask app that provides a polished dashboard for triggering an outbound AI sales call and a Twilio voice webhook flow for booking demos.

## Features
- Dashboard UI at `/dashboard`
- Outbound call launcher via `/trigger_call`
- Twilio voice webhook flow at `/voice` and `/process`
- Simulated mode for local testing without a paid Twilio account
- Booking persistence in `student_bookings.json`

## Setup
1. Create a `.env` file from `.env.example`.
2. Fill in your Twilio credentials if you want real calls. For local testing, keep `SIMULATE_MODE=true`.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open http://localhost:5000/dashboard

## Demo flow
- Enter a phone number and click **Call**.
- The app will either simulate a call or queue a real Twilio outbound call.
- If the webhook is invoked, it will offer a demo booking flow.

## Notes
- For real Twilio webhook testing, expose the local server with ngrok and set `VOICE_WEBHOOK_URL` to the public URL.
- The dashboard UI includes a connecting animation and status updates for the call experience.
=======
# ai_sales
>>>>>>> d86783eb73da359ff0a68e7317c0f2bbeccfc32b
