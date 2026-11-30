class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price_map = {products[i]: prices[i] for i in range(len(products))}
        self.customer_count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1
        bill = sum(amount[i] * self.price_map[product[i]] for i in range(len(product)))
        if self.customer_count % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        return bill
