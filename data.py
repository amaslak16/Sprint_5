from uuid import uuid4


PASSWORD = "Qwerty123"


def unique_email():
    return f"test-user-{uuid4().hex[:10]}@example.com"
