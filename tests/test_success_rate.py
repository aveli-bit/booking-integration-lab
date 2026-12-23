import pytest

from success_rate import success_rate


@pytest.mark.parametrize(
    ("statuses", "expected"),
    [
        ([], None),
        (["blocked"], 0.0),
        (["passed", "failed", "blocked", "passed"], 0.5),
        (["passed", "passed"], 1.0),
    ],
)
def test_success_rate(statuses, expected):
    assert success_rate([{"status": status} for status in statuses]) == expected
