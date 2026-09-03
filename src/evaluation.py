import re, math


class Evaluation:
    def evaluate_password(self, password: str, levenshtein_distances: dict) -> dict:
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

        # Calculate the necessary distance that indicates high similarity.
        necessary_distance = math.ceil(password_length * 0.25)

        similar_passwords = {}
        for variations_distance in levenshtein_distances.values():
            # Although it might look unnecessary, this avoids the loop if no value is below the necessary distance.
            minimum = min(variations_distance.values())
            if minimum <= necessary_distance:
                for key, value in variations_distance.items():
                    if value <= necessary_distance:
                        if key not in similar_passwords:
                            similar_passwords[key] = value
                        elif value < similar_passwords[key]:
                            similar_passwords[key] = value
        if similar_passwords:
            criterion["similar_passwords"] = dict(similar_passwords)

        # There are more criterion that will be evaluated.
        return criterion
