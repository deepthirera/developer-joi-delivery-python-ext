from dataclasses import dataclass
from typing import List

from ..domain.grocery_product import GroceryProduct
from ..domain.grocery_store import GroceryStore


@dataclass
class ProductStockStatus:
    product_id: str
    product_name: str
    available_stock: int
    threshold: int


@dataclass
class InventoryHealthReport:
    store_id: str
    store_name: str
    low_stock: List[ProductStockStatus]
    healthy_stock: List[ProductStockStatus]


class InventoryService:
    def __init__(self, stores: List[GroceryStore], products: List[GroceryProduct]):
        self.stores = {s.outlet_id: s for s in stores}
        self.products = products

    def get_inventory_health(self, store_id: str) -> InventoryHealthReport | None:
        store = self.stores.get(store_id)
        if store is None:
            return None

        store_products = [p for p in self.products if p.store and p.store.outlet_id == store_id]

        low_stock = []
        healthy_stock = []
        for p in store_products:
            status = ProductStockStatus(
                product_id=p.product_id,
                product_name=p.product_name,
                available_stock=p.available_stock,
                threshold=p.threshold,
            )
            if p.available_stock <= p.threshold:
                low_stock.append(status)
            else:
                healthy_stock.append(status)

        return InventoryHealthReport(
            store_id=store_id,
            store_name=store.name,
            low_stock=low_stock,
            healthy_stock=healthy_stock,
        )
