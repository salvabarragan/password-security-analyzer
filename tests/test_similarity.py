import pytest
from src.similarity import LevenshteinDistance


@pytest.fixture
def password():
    return LevenshteinDistance()


class TestSimilarity:
    def test_calculate_distance(self, password):
        # It is 0 because it is the same password.
        assert password.calculate_distance("P4sSw0Rd", "P4sSw0Rd") == 0

    def test_find_similar_passwords(self, password):
        # 'password' is the most common password in the dataset compared with 'P4sSw0Rd'.
        assert password.find_similar_passwords("P4sSw0Rd")["password"] == 5
