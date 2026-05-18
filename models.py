class Bet:
    def __init__(self, horse, amount, odds):
        self.horse = horse
        self.amount = amount
        self.odds = odds
        self.result = None
        self.profit = 0

    def calculate_result(self, winner):
        if self.horse == winner:
            self.result = "win"
            self.profit = (self.amount * self.odds)
        else:
            self.result = "lose"
            self.profit = -self.amount

    def show_info(self):
        print("\n=== BET INFO ===")
        print(f"Horse  : {self.horse}")
        print(f"Amount : {self.amount}")
        print(f"Odds   : {self.odds}")
        print(f"Result : {self.result}")
        print(f"Profit : {self.profit}")

    def to_dict(self):
        return {
            "horse": self.horse,
            "amount": self.amount,
            "odds": self.odds,
            "result": self.result,
            "profit": self.profit
        }