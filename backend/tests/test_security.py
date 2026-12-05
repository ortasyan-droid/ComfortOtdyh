
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


def test_password_hash():
    password = "password123"

    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed)


def test_wrong_password():
    hashed = hash_password("password123")

    assert not verify_password("wrongpassword", hashed)


def test_create_and_decode_token():
    email = "user@test.com"

    token = create_access_token(
        data={"sub": email}
    )

    decoded_email = decode_access_token(token)

    assert decoded_email == email


def test_invalid_token():
    result = decode_access_token("invalid.token.value")

    assert result is None
