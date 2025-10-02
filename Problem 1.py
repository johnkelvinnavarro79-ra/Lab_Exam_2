class FlamesGame:
    def __init__(self, name1, name2):
        self.name1 = name1
        self.name2 = name2
        self.remaining_name1 = ""
        self.remaining_name2 = ""
        self.count1 = 0
        self.count2 = 0
        self.total_count = 0
        self.result = ""

    def remove_common_characters(self):
        name1_list = list(self.name1.lower())
        name2_list = list(self.name2.lower())

        common_chars = set(name1_list) & set(name2_list)

        for char in common_chars:
            name1_list = [ch for ch in name1_list if ch != char]
            name2_list = [ch for ch in name2_list if ch != char]

        self.remaining_name1 = ''.join(name1_list)
        self.remaining_name2 = ''.join(name2_list)

    def calculate_counts(self):
        self.count1 = len(self.remaining_name1.replace(" ", ""))
        self.count2 = len(self.remaining_name2.replace(" ", ""))
        self.total_count = self.count1 + self.count2

    def get_result(self):
        if self.total_count == 0:
            self.result = "Not compatible! Single forever </3"
            return

        flames = ['F', 'L', 'A', 'M', 'E', 'S']
        index = self.total_count - 1
        result_letter = flames[index % len(flames)]

        result_map = {
            'F': 'Friendship',
            'L': 'Love',
            'A': 'Affection',
            'M': 'Marriage',
            'E': 'Enemies',
            'S': 'Siblings'
        }

        self.result = result_map[result_letter]

    def display_results(self):
        print(f"\nYour Name: {self.name1}")
        print(f"Partner Name: {self.name2}")
        print(f"Your name remaining: {self.remaining_name1}")
        print(f"Your crush remaining: {self.remaining_name2}")
        print(f"Count remaining (your name): {self.count1}")
        print(f"Count remaining (crush name): {self.count2}")
        print(f"Sum: {self.total_count}")
        print(f"Result Relationship: {self.result}")


def flames_game():
    name1 = input("Enter your name: ")
    name2 = input("Enter your crush's name: ")

    game = FlamesGame(name1, name2)

    game.remove_common_characters()
    game.calculate_counts()
    game.get_result()

    game.display_results()

flames_game()
