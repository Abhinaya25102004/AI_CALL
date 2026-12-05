import json
import os
import uuid
from datetime import datetime, timezone


class BookingSystem:
    def __init__(self, path: str):
        self.path = path
        self.bookings = self._load_bookings()

    def _load_bookings(self) -> list[dict]:
        if not os.path.exists(self.path):
            return []

        with open(self.path, "r", encoding="utf-8") as handle:
            data = json.load(handle)

        return data if isinstance(data, list) else []

    def _save_bookings(self) -> None:
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(self.bookings, handle, indent=2)

    def add_booking(self, booking: dict) -> dict:
        booking = dict(booking)
        booking.setdefault("id", str(uuid.uuid4())[:8])
        booking.setdefault("timestamp", datetime.now(timezone.utc).isoformat())
        self.bookings.append(booking)
        self._save_bookings()
        return booking

    def list_bookings(self) -> list[dict]:
        return self.bookings
