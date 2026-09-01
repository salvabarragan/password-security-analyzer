import re


class Evaluation:
    def evaluate_password(self, password: str, levenshtein_distances: dict) -> dict:
        criterion_scores = {"length": 0.0}

        password_length = len(password)
        if password_length < 8:
            return criterion_scores
        elif password_length >= 16:
            criterion_scores["length"] = 1.0
        else:
            criterion_scores["length"] = (password_length - 7) * 0.11

        criterion_scores["diversity"] = 0.0
        if re.match(r"^(?=.*[A-Z]).+$", password):
            criterion_scores["diversity"] += 0.23
        if re.match(r"(?=.*[a-z]).+$", password):
            criterion_scores["diversity"] += 0.23
        if re.match(r"(?=.*\d).+$", password):
            criterion_scores["diversity"] += 0.25
        if re.match(r"(?=.*[^a-zA-Z0-9\s]).+$", password):
            criterion_scores["diversity"] += 0.25

        # There are more criterion that will be evaluated.
        return criterion_scores
