import pytest
from src.transformations import PasswordVariations


@pytest.fixture
def password_variations():
    return PasswordVariations()


class TestEvaluation:
    def test_generate_variations(self, password_variations):
        password = "P4sSw0Rd"
        variations = password_variations.generate_variations(password)

        assert variations[0] == password  # It first includes the original version.
        assert (
            variations[1] == password.lower()
        )  # The second variation puts it in lower case.
        assert (
            variations[2] == "password"
        )  # The third variation translates the leet speak.
        assert (
            variations[3] == "password"
        )  # The last variation does nothing becuases it does not have numbers at the end.
