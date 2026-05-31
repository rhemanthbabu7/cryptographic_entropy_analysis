from app.services.password_generator import PasswordGenerator
from app.services.entropy_analyzer import EntropyAnalyzer
from app.services.password_validator import PasswordValidator
from app.services.brute_force_estimator import BruteForceEstimator

from app.core.config import Config
from app.utils.helpers import print_separator


def run():

    print_separator()

    print("Cryptographic Entropy Analyzer")

    print_separator()

    password = PasswordGenerator.generate_password(
        Config.PASSWORD_LENGTH
    )

    entropy = (
        EntropyAnalyzer.calculate_entropy(
            password
        )
    )

    strength = (
        EntropyAnalyzer.classify_strength(
            entropy
        )
    )

    validation = (
        PasswordValidator.validate(
            password
        )
    )

    years = (
        BruteForceEstimator.estimate(
            entropy
        )
    )

    print(f"Generated Password: {password}")
    print(f"Entropy: {entropy} bits")
    print(f"Strength: {strength}")
    print(f"Estimated crack time: {years} years")

    print("\nValidation")

    for key, value in validation.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    run()