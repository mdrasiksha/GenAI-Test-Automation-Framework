
from utils.access_control import can_access_document


def test_user_can_access_own_document():

    result = can_access_document(
        "user_A",
        "user_A"
    )

    assert result is True


def test_user_cannot_access_another_users_document():

    result = can_access_document(
        "user_A",
        "user_B"
    )

    assert result is False


def test_different_users_cannot_access_documents():

    result = can_access_document(
        "user_B",
        "user_A"
    )

    assert result is False
