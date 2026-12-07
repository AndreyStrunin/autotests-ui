from pydantic import BaseModel, Field


class Market(BaseModel):
    id: int
    name: str


class Product(BaseModel):
    name: str
    price: float = Field(..., gt=0)
    tags: list[str] = []
    market: Market


product_data = {
    'name': 'Phone',
    'price': 499.99,
    'tags': ['phone', 'electronics'],
    'market': {
        'id': 1,
        'name': 'Apple'
    }
}

product = Product(**product_data)
print(product.market.name)

new_product = Product(
    name='Phone',
    price=499.99,
    tags=['phone', 'electronics'],
    market=Market(id=1, name='Apple')
)
print(new_product)
