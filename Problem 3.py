import random
print("BASTE&ETSAB Lottery")
print("All numbers must be between 1 and 60 and must be unique.")
class LotteryGame:
    def __init__(self):
        self.player_numbers = []
        self.winning_numbers = []
        self.prize = 0

    def get_player_numbers(self):
        while True:
            try:
                player_input = input("Enter your 6 numbers (separated by spaces): ").split()
                self.player_numbers = [int(num) for num in player_input]

                if len(self.player_numbers) != 6:
                    print("You must enter exactly 6 numbers. Try again.")
                    continue

                if any(num < 1 or num > 60 for num in self.player_numbers) or len(set(self.player_numbers)) != 6:
                    print("All numbers must be between 1 and 60 and must be unique. Try again.")
                    continue

                break
            except ValueError:
                print("Invalid input. Please enter valid numbers.")

    def generate_winning_numbers(self):
        self.winning_numbers = random.sample(range(1, 61), 6)
        print(f"\nWinning Numbers: {sorted(self.winning_numbers)}")

    def calculate_prize(self):
        matched_numbers = len(set(self.winning_numbers) & set(self.player_numbers))

        if matched_numbers == 6:
            self.prize = 1000000
        elif matched_numbers == 0:
            self.prize = 0
        else:
            self.prize = matched_numbers * 1000

    def display_results(self):
        if self.prize == 1000000:
            print("Congratulations! You've won the jackpot of 1 million pesos!")
        elif self.prize > 0:
            print(f"Congratulations! You matched {self.prize // 1000} numbers and won {self.prize} pesos.")
        else:
            print("Sorry, no matches. Better luck next time!")

    def play(self):
        self.get_player_numbers()
        self.generate_winning_numbers()
        self.calculate_prize()
        self.display_results()

def main():
    game = LotteryGame()
    game.play()

if __name__ == "__main__":
    main()
