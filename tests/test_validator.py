from app.services.password_validator import PasswordValidator


def test_validator():

    password = "Strong@123"

    result = PasswordValidator.validate(
        password
    )

    assert result["length"]