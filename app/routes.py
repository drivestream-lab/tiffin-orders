import uuid
from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException
from tiffin_common.status import OrderStatus

from .events import publish
from .store import orders

router = APIRouter(prefix="/orders")


def _move(order_id: str, allowed: tuple[OrderStatus, ...], to: OrderStatus) -> dict:
    order = orders.get(order_id)
    if not order:
        raise HTTPException(404)
    if order["status"] not in allowed:
        raise HTTPException(409, f"order_is_{order['status']}")
    order["status"] = to
    publish(f"order.{to}", order)
    return order


@router.post("")
def place(body: dict):
    order = {"id": f"o-{uuid.uuid4().hex[:6]}", "customer_id": body["customer_id"],
             "restaurant_id": body["restaurant_id"], "items": body["items"], "address": body["address"],
             "status": OrderStatus.PLACED, "placed_at": datetime.now(UTC).isoformat()}
    orders[order["id"]] = order
    publish("order.placed", order)
    return order


@router.get("/{order_id}")
def get_order(order_id: str):
    if order_id not in orders:
        raise HTTPException(404)
    return orders[order_id]


@router.get("")
def list_orders(status: str | None = None):
    return [o for o in orders.values() if status is None or o["status"] == status]


@router.post("/{order_id}/accept")
def accept(order_id: str):
    """Called by tiffin-restaurants, or by the console after support phones the restaurant."""
    return _move(order_id, (OrderStatus.PLACED,), OrderStatus.ACCEPTED)


@router.post("/{order_id}/cancel")
def cancel(order_id: str):
    """Called when the restaurant rejects, the customer cancels, or support cancels."""
    return _move(order_id, (OrderStatus.PLACED, OrderStatus.ACCEPTED), OrderStatus.CANCELLED)


@router.post("/{order_id}/ready")
def ready(order_id: str):
    return _move(order_id, (OrderStatus.ACCEPTED,), OrderStatus.READY)


@router.post("/{order_id}/pickup")
def pickup(order_id: str):
    return _move(order_id, (OrderStatus.READY,), OrderStatus.PICKED_UP)


@router.post("/{order_id}/deliver")
def deliver(order_id: str):
    return _move(order_id, (OrderStatus.PICKED_UP,), OrderStatus.DELIVERED)
