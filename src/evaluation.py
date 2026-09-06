import re, math
from similarity import LevenshteinDistance
from transformations import PasswordVariations
from dataset import ImportPasswords


class Evaluation:
    def evaluate_password(self, password: str) -> dict:
        criterion = {"scores": {"length": 0.0}, "similar_passwords": {}}

        password_length = len(password)
        if password_length < 8:
            return criterion
        elif password_length >= 16:
            criterion["scores"]["length"] = 1.0
        else:
            criterion["scores"]["length"] = (password_length - 7) / 9

        criterion["scores"]["diversity"] = 0.0
        if re.match(r"^(?=.*[A-Z]).+$", password):
            criterion["scores"]["diversity"] += 0.25
        if re.match(r"(?=.*[a-z]).+$", password):
            criterion["scores"]["diversity"] += 0.25
        if re.match(r"(?=.*\d).+$", password):
            criterion["scores"]["diversity"] += 0.25
        if re.match(r"(?=.*[^a-zA-Z0-9\s]).+$", password):
            criterion["scores"]["diversity"] += 0.25

        distances = {}
        variations = PasswordVariations()
        levenshtein = LevenshteinDistance(ImportPasswords().import_passwords())

        for password_variation in variations.generate_variations(password):
            similar_passwords = levenshtein.find_similar_passwords(password_variation)
            distances[password_variation] = similar_passwords

        criterion["similar_passwords"] = distances

        # There are more criterion that will be evaluated.
        return criterion
