import re


class PasswordVariations:
    def generate_variations(self, password):
        def leet_speak(password):
            number_transformations = {
                "4": "a",
                "8": "b",
                "3": "e",
                "6": "g",
                "1": "i",
                "0": "o",
                "5": "s",
                "7": "t",
                "2": "z",
            }

            letter_transformations = {
                "@": "a",
                "(": "c",
                "€": "e",
                "#": "h",
                "!": "i",
                "$": "s",
                "+": "t",
                "v": "u",
                "¥": "y",
            }

            password = list(password)
            for i in range(len(password)):
                if change := number_transformations.get(password[i]):
                    password[i] = change

            for i in range(len(password)):
                if change := letter_transformations.get(password[i]):
                    password[i] = change
                    
            return "".join(password)

        variations = [
            password
        ]  # It first includes the original version so the others modules do not have to include them.

        variations.append(password.lower())
        variations.append(leet_speak(variations[-1]))
        variations.append(re.sub(r"\d+$", "", variations[-1]))

        return variations
