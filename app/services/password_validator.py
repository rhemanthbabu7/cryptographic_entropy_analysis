import string


class PasswordValidator:

    @staticmethod
    def validate(password):

        checks = {
            "length": len(password) >= 8,
            "uppercase":
                any(c.isupper() for c in password),
            "lowercase":
                any(c.islower() for c in password),
            "digits":
                any(c.isdigit() for c in password),
            "special_characters":
                any(
                    c in string.punctuation
                    for c in password
                )
        }

        return checks