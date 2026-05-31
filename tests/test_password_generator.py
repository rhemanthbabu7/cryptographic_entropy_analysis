from app.services.password_generator import PasswordGenerator


def test_password_generation():

    password = (
        PasswordGenerator.generate_password()
    )

    assert len(password) == 16