import pytest
from src.similarity import LevenshteinDistance
from src.dataset import ImportPasswords


@pytest.fixture
def levenshtein():
    return LevenshteinDistance(ImportPasswords().import_passwords())


class TestSimilarity:
    def test_calculate_distance(self, levenshtein):
        # It is 0 because it is the same password.
        assert levenshtein.calculate_distance("P4sSw0Rd", "P4sSw0Rd") == 0

    def test_find_similar_passwords(self, levenshtein):
        # 'p4ssw0rd' has a distance that enters in the threshold, so it is shown with 'password', which is similar.
        assert levenshtein.find_similar_passwords("p4ssw0rd")["password"] == 2

    def test_find_similar_password_unfound(self, levenshtein):
        # 'P4sSw0Rd123_' does not exceed the threshold with 'password', so it is not shown.
        with pytest.raises(KeyError):
            levenshtein.find_similar_passwords("P4sSw0Rd123_")["password"]
