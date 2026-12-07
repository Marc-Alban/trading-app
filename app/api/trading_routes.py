from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from typing import Optional

import os

from ..services.trading_service import TradingService

router = APIRouter()
service = TradingService()

API_TOKEN = os.getenv('API_TOKEN')


def _require_api_token(x_api_key: Optional[str]) -> None:
    """Reject order placement unless a valid API token is provided."""
    if not API_TOKEN:
        raise HTTPException(status_code=503, detail='Order placement disabled: API_TOKEN not configured')
    if not x_api_key or x_api_key != API_TOKEN:
        raise HTTPException(status_code=401, detail='Invalid or missing X-API-Key header')

class OrderRequest(BaseModel):
    pair: str
    order_type: str
    order_ordertype: str
    volume: float
    price: Optional[float] = None

@router.get('/status')
async def status():
    """Runtime status: trading mode and whether order placement is enabled."""
    return {
        'mode': 'demo' if service.demo_mode else 'live',
        'order_endpoint_enabled': bool(API_TOKEN),
    }

@router.get('/balance')
async def balance():
    try:
        return await service.get_balance()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.get('/ticker/{pair}')
async def ticker(pair: str):
    try:
        return await service.get_ticker(pair)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.get('/ohlc/{pair}')
async def ohlc(pair: str, interval: int = 60):
    try:
        return await service.get_ohlc(pair, interval)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post('/order')
async def order(req: OrderRequest, x_api_key: Optional[str] = Header(default=None)):
    _require_api_token(x_api_key)
    try:
        return await service.place_order(req.pair, req.order_type, req.order_ordertype, req.volume, req.price)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.get('/orders')
async def open_orders():
    try:
        return await service.get_open_orders()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.get('/history')
async def history():
    try:
        return await service.get_trade_history()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

