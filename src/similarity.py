class WeightedLevenshtein:
    
    # This dataset is used just to show how the class works.
    dataset = { 
        "password",
        "password123",
        "123456",
        "12345678",
        "qwerty",
        "qwerty123",
        "abc123",
        "admin",
        "welcome",
        "letmein",
        "monkey",
        "dragon",
        "football",
        "iloveyou",
        "sunshine",
        "master",
        "login",
        "hello",
        "secret"
    }

    def __init__(self, password: str) -> None:
        self.password = password

    def calculate_distance(self, common_password): # It uses the Levenshtein distance.
        password = list(self.password)
        matrix = [[0] * (len(common_password) + 1) for _ in range(len(password) + 1)]

        for i in range(len(password) + 1): # It creates the vertical template.
            matrix[i][0] = i

        for j in range(len(common_password) + 1): # It creates the horizontal template.
            matrix[0][j] = j
        
        # It calculates the Levenshtein distance.
        for i in range(1, len(password) + 1):
            for j in range(1, len(matrix[0])):
                if password[i - 1] == common_password[j - 1]:
                    x = 0
                else:
                     x = 1
                a = matrix[i][j-1] + 1 # Left
                b = matrix[i-1][j] + 1 # Upper
                c = matrix[i-1][j-1] + x # Diagonal
                matrix[i][j] = min(a, b, c)
        return matrix[-1][-1]

    def find_similar_passwords(self):
        x = {}

        for common_password in self.dataset:
            distance = self.calculate_distance(common_password)
            x[common_password] = distance
        return x


if __name__ == "__main__":
    a = WeightedLevenshtein("P4sSw0Rd")
    key_data = a.find_similar_passwords()

    min_distance = min(key_data.values())
    for password, distance in key_data.items():
        if min_distance == distance:
            print(password)
