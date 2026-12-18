class StockSpanner:

    def __init__(self):
        self.prices = []
        

    def next(self, price: int) -> int:
        self.prices.append(price)
        consecutive_days = 0
        for i in range(len(self.prices) - 1, -1, -1):
            if self.prices[i] <= self.prices[-1]:
                consecutive_days += 1
            else:
                break
        return consecutive_days

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)