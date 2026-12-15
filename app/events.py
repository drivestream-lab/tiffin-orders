from .bus import bus

TOPIC = "orders"


def publish(event: str, order: dict) -> None:
    """Publish an order event (order.placed, order.accepted, order.ready, order.picked-up, order.delivered,
    order.cancelled)."""
    bus.send(TOPIC, {"type": event, "order_id": order["id"], "status": order["status"],
                     "restaurant_id": order["restaurant_id"]})
