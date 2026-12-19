class StockSpanner:

    def __init__(self):
        self.prices = []
        self.spans = []

    def next(self, price: int) -> int:
        self.prices.append(price)
        consecutive_days = 0
        i = len(self.prices) - 1
        self.spans.append(1)
        while i >= 0:
            if self.prices[i] <= self.prices[-1]:
                consecutive_days += self.spans[i]
                i = i - self.spans[i]
            else:
                break

        self.spans[-1] = consecutive_days
        return consecutive_days


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)