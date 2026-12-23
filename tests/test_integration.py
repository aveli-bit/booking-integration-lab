from service import BookingService


def test_real_http_service(start_http):
    post = start_http(BookingService())
    assert post('{"room":"A101"}') == (201, {"booking_id": 1, "room": "A101"})
    assert post('{"room":""}') == (400, {"error": "invalid_request"})
    assert post('{"room":"B202"}') == (201, {"booking_id": 2, "room": "B202"})
