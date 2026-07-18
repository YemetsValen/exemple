from products.exceptions import ProductAlreadyExistsException, ProductNotFoundException


class ProductManager:
    def __init__(self):
        self.products = []

    def _find_index(self, product_id: int) -> int:
        for index, product in enumerate(self.products):
            if product.id == product_id:
                return index
        return -1

    def add(self, item):
        if self._find_index(item.id) != -1:
            raise ProductAlreadyExistsException("Product already exists")
        self.products.append(item)

    def get(self, product_id):
        index = self._find_index(product_id)
        if index == -1:
            raise ProductNotFoundException("Product not found")
        return self.products[index]

    def update(self, product_id, product):
        index = self._find_index(product_id)
        if index == -1:
            raise ProductNotFoundException("Product not found")
        self.products[index] = product

    def delete(self, product_id):
        index = self._find_index(product_id)
        if index == -1:
            raise ProductNotFoundException("Product not found")
        del self.products[index]


product_manager = ProductManager()
