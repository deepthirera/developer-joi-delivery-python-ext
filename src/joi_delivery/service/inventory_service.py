from dataclasses import dataclass
from typing import List

from ..domain.grocery_product import GroceryProduct
from ..domain.grocery_store import GroceryStore

STOCK_LEVEL_LOW = "low"
STOCK_LEVEL_HEALTHY = "healthy"


@dataclass
class ProductStockStatus:
    product_id: str
    product_name: str
    available_stock: int
    stock_level: str


@dataclass
class InventoryHealthReport:
    store_id: str
    store_name: str
    stocks: List[ProductStockStatus]


class InventoryService:
    def __init__(self, stores: List[GroceryStore], products: List[GroceryProduct]):
        self.stores = {s.outlet_id: s for s in stores}
        self.products = products

    def get_inventory_health(self, store_id: str) -> InventoryHealthReport | None:
        store = self.stores.get(store_id)
        if store is None:
            return None

        store_products = [p for p in self.products if p.store and p.store.outlet_id == store_id]

        stocks = []
        for p in store_products:
            stock_level = STOCK_LEVEL_LOW if p.available_stock <= p.threshold else STOCK_LEVEL_HEALTHY
            stocks.append(
                ProductStockStatus(
                    product_id=p.product_id,
                    product_name=p.product_name,
                    available_stock=p.available_stock,
                    stock_level=stock_level,
                )
            )

        return InventoryHealthReport(store_id=store_id, store_name=store.name, stocks=stocks)
