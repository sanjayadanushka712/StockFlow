# from app.schemas.products import ProductResponse
from app.schemas.products import ProductResponse


class FakeProduct:
    id = 1
    sku = "LAPTOP-001"
    name = "Laptop"
    description = "Development laptop"
    price = 150000
    is_active = True


product = FakeProduct()

response = ProductResponse.model_validate(product)

print(response)
print(response.model_dump())