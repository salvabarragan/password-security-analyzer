from pathlib import Path


class ImportPasswords:
    def import_passwords(self):
        passwords = set()

        path = Path(__file__).resolve().parent.parent / "data" / "common_passwords.txt"

        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                passwords.add(line.strip())

        return passwords
