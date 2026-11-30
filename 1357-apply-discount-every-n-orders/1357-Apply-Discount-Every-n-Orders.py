class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.cena = dict(zip(products, prices))
        self.licznik = 0


    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.licznik += 1
        bill = 0
        for p, a in zip(product, amount):
            bill += self.cena[p] * a

        
        if self.licznik % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)