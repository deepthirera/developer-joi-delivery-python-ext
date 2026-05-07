from dataclasses import dataclass
from typing import List

from ..domain.grocery_store import GroceryStore


@dataclass
class DeliveryEstimate:
    store_id: str
    store_name: str
    estimated_minutes: int


class DeliveryService:
    def __init__(self, stores: List[GroceryStore]):
        self.stores = {s.outlet_id: s for s in stores}

    def estimate_delivery(self, store_id: str) -> DeliveryEstimate | None:
        store = self.stores.get(store_id)
        if store is None:
            return None
        return DeliveryEstimate(
            store_id=store_id,
            store_name=store.name,
            estimated_minutes=store.delivery_minutes,
        )
