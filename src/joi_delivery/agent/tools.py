"""
Tools that wrap the JOI Delivery REST APIs.

Each tool makes an HTTP call to the running FastAPI server at JOI_DELIVERY_BASE_URL.
These functions are framework-agnostic — wire them into whichever agent framework you choose.

Available seed data:
    user_id:  "user101"
    store_id: "store101"  (Fresh Picks)
    products: product101 (Wheat Bread), product102 (Spinach), product103 (Crackers)
"""

import httpx

from joi_delivery.agent.config import JOI_DELIVERY_BASE_URL


def add_to_cart(user_id: str, product_id: str, outlet_id: str) -> dict:
    """
    Add a product to a user's cart.

    Args:
        user_id:   e.g. "user101"
        product_id: e.g. "product101"
        outlet_id:  the store the product belongs to, e.g. "store101"

    Returns:
        Cart confirmation including cart details, product added, and selling price.
    """
    response = httpx.post(
        f"{JOI_DELIVERY_BASE_URL}/cart/product",
        json={"user_id": user_id, "product_id": product_id, "outlet_id": outlet_id},
    )
    return response.json()



