import secrets #CSPRING: Cryptographically Secure Pseudo-Random Number Generator
import string


class PasswordGenerator:

    @staticmethod
    def generate_password(length=16):

        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = ''.join(
            secrets.choice(characters)
            for _ in range(length)
        )

        return password