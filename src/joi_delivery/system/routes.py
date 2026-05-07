import os

import httpx
from fastapi import APIRouter

router = APIRouter(tags=["system"])

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


@router.get("/health")
async def health_check():
    return {"status": "healthy"}


@router.get("/ollama/health")
async def ollama_health():
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            response.raise_for_status()
            models = [m["name"] for m in response.json().get("models", [])]
            return {"status": "reachable", "url": OLLAMA_BASE_URL, "models": models}
    except Exception as e:
        return {"status": "unreachable", "url": OLLAMA_BASE_URL, "error": str(e)}


@router.get("/")
async def root():
    return {
        "message": "Welcome to JOI Delivery",
        "description": "A thoughtful, technology-first food and grocery delivery platform",
        "version": "0.1.0",
        "endpoints": {
            "cart": {"add_product": "/cart/product", "view_cart": "/cart/view?user_id={user_id}"},
            "inventory": {"health_check": "/inventory/health?store_id={store_id}"},
            "system": {"health": "/health", "root": "/"},
        },
    }
