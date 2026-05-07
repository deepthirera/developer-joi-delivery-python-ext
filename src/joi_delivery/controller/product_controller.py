from fastapi import APIRouter, Depends, Query

from ..dependencies import get_product_service
from ..service.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/search")
def search_products(
    q: str = Query(..., min_length=3, description="Partial or full product name (minimum 3 characters)"),
    product_service: ProductService = Depends(get_product_service),
):
    results = product_service.search_products(q)
    return {"query": q, "results": [p.to_json() for p in results]}
