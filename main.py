class Kassa:
    def __init__(self):
        self.balance = 0
    def top_up(self,X):
        self.balance +=X
    def count_1000(self):
        return self.balance // 1000
    def take_away(self,X):
        if X>self.balance:
            raise ValueError("Нет такой суммы в кассе, будьте по скромнее!")
        self.balance -=X

if __name__ == "__main__":
    kassa = Kassa()

    try:
        cash_in = int(input("Сколько денег вносим в кассу?: "))
        kassa.top_up(cash_in)
        print(f"Текущий баланс: {kassa.balance}")
        thousands = kassa.count_1000()
        print(f"Кол-во тысячных купюр в кассе: {thousands}")
        redemption = int(input("Сколько денег изымаем из кассы?: "))
        kassa.take_away(redemption)
        print(f"Баланс после инкасации: {kassa.balance}")

    except ValueError as e:
        print(e)