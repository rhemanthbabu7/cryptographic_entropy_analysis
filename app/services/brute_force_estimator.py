class BruteForceEstimator:

    @staticmethod
    def estimate(entropy):

        guesses_per_second = 1e9

        seconds = (
            2 ** entropy
        ) / guesses_per_second

        years = (
            seconds / 60 / 60 / 24 / 365
        )

        return round(years, 2)