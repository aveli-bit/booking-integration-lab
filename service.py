from itertools import count


class BookingService:
    def __init__(self):
        self._ids = count(1)
        self._bookings = {}

    def create(self, room):
        if not isinstance(room, str) or not room.strip():
            raise ValueError("invalid room")
        booking_id = next(self._ids)
        booking = {"booking_id": booking_id, "room": room}
        self._bookings[booking_id] = booking
        return booking.copy()
