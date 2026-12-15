from dataclasses import dataclass, field
from enum import Enum

class Status(Enum):
    PLACED = "placed"
    PACKED = "packed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"

@dataclass
class OrderLine:
    sku: str
    quantity: int
    unit_price_cents: int

@dataclass
class Order:
    id: str
    customer_id: str
    status: Status
    lines: list[OrderLine] = field(default_factory=list)

    def cancel(self):
        """Cancels the whole order. Only allowed before it is packed."""
        if self.status is not Status.PLACED:
            raise ValueError("can only cancel a placed order")
        self.status = None
