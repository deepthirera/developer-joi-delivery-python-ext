from http import HTTPStatus

from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse

from ..dependencies import get_delivery_service
from ..service.delivery_service import DeliveryService

router = APIRouter(prefix="/delivery", tags=["delivery"])


@router.get("/estimate")
def get_delivery_estimate(
    store_id: str = Query(..., description="Store ID"),
    delivery_service: DeliveryService = Depends(get_delivery_service),
):
    estimate = delivery_service.estimate_delivery(store_id)
    if estimate is None:
        return JSONResponse(status_code=HTTPStatus.NOT_FOUND, content={"message": f"Store '{store_id}' not found"})
    return {
        "store_id": estimate.store_id,
        "store_name": estimate.store_name,
        "estimated_minutes": estimate.estimated_minutes,
    }
