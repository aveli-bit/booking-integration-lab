class Stub:
    def create(self, room):
        return {"booking_id": 1, "room": room}


def test_contract_with_stub(start_http):
    post = start_http(Stub())
    assert post('{"room":"A101"}') == (201, {"booking_id": 1, "room": "A101"})
    assert post('{"room":" "}') == (400, {"error": "invalid_request"})
    assert post('{broken') == (400, {"error": "invalid_request"})
    assert post('{}', '/missing') == (404, {"error": "not_found"})
