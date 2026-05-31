from app.services.entropy_analyzer import EntropyAnalyzer


def test_entropy():

    password = "Abc@1234"

    entropy = (
        EntropyAnalyzer.calculate_entropy(
            password
        )
    )

    assert entropy > 0