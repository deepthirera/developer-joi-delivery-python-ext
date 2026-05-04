from http import HTTPStatus

from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse

from ..dependencies import get_inventory_service
from ..service.inventory_service import InventoryService
from .models import InventoryHealthResponse, StockResponse

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/health", response_model=InventoryHealthResponse)
def fetch_store_inventory_health(
    store_id: str = Query(..., description="Store ID"),
    inventory_service: InventoryService = Depends(get_inventory_service),
):
    report = inventory_service.get_inventory_health(store_id)
    if report is None:
        return JSONResponse(status_code=HTTPStatus.NOT_FOUND, content={"message": f"Store '{store_id}' not found"})
    return InventoryHealthResponse(
        store_id=report.store_id,
        store_name=report.store_name,
        low_stock=[
            StockResponse(
                product_id=p.product_id,
                product_name=p.product_name,
                available_stock=p.available_stock,
                threshold=p.threshold,
            )
            for p in report.low_stock
        ],
        healthy_stock=[
            StockResponse(
                product_id=p.product_id,
                product_name=p.product_name,
                available_stock=p.available_stock,
                threshold=p.threshold,
            )
            for p in report.healthy_stock
        ],
    )
