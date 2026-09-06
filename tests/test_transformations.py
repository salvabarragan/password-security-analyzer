import pytest
from src.transformations import PasswordVariations


@pytest.fixture
def password_variations():
    return PasswordVariations()


class TestPasswordTransformations:
    def test_generate_variations(self, password_variations):
        password = "P4sSw0Rd123_"
        variations = password_variations.generate_variations(password)

        assert variations[0] == password  # It first includes the original version.
        assert (
            variations[1] == password.lower()
        )  # The second variation puts it in lower case.
        assert (
            variations[2] == "p4ssw0rd"
        )  # The third variation removes trailing characters.
        assert (
            variations[3] == "password"
        )  # The last variation translates the leet speak.
