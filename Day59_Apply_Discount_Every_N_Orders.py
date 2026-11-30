class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.customer_count = 0
        # Map each product ID to its price for O(1) lookup
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.customer_count += 1
        
        # Calculate the base subtotal
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        # Apply discount to every n-th customer
        if self.customer_count % self.n == 0:
            return subtotal * ((100 - self.discount) / 100.0)
            
        return float(subtotal)

        

