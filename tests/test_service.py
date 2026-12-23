import pytest

from service import BookingService


def test_sequential_identifiers():
    service = BookingService()
    assert service.create("A101") == {"booking_id": 1, "room": "A101"}
    assert service.create("B202") == {"booking_id": 2, "room": "B202"}


@pytest.mark.parametrize("room", ["", " ", None, 42])
def test_bad_room(room):
    with pytest.raises(ValueError):
        BookingService().create(room)
