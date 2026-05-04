from pydantic import BaseModel, Field


class AddProductRequest(BaseModel):
    user_id: str = Field(..., description="User ID")
    product_id: str = Field(..., description="Product ID")
    outlet_id: str = Field(..., description="Outlet ID")


class CartProductInfo(BaseModel):
    cart: dict
    product: dict
    selling_price: float | None = None

class StockResponse(BaseModel):
    product_id: str
    product_name: str
    available_stock: int
    threshold: int

class InventoryHealthResponse(BaseModel):
    store_id: str
    store_name: str
    low_stock: list[StockResponse]
    healthy_stock: list[StockResponse]