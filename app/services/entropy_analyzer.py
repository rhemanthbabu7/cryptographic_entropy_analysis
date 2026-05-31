import math
import string


class EntropyAnalyzer:

    @staticmethod
    def calculate_entropy(password):

        charset_size = 0

        if any(c.islower() for c in password):
            charset_size += 26

        if any(c.isupper() for c in password):
            charset_size += 26

        if any(c.isdigit() for c in password):
            charset_size += 10

        if any(c in string.punctuation for c in password):
            charset_size += 32

        entropy = (
            len(password)
            * math.log2(charset_size)
        )

        return round(entropy, 2)

    @staticmethod
    def classify_strength(entropy):

        if entropy < 30:
            return "Weak"

        elif entropy < 50:
            return "Moderate"

        elif entropy < 80:
            return "Strong"

        return "Very Strong"