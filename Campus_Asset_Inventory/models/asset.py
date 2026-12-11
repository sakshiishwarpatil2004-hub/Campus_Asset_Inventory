from dataclasses import dataclass, field
from datetime import datetime
from models.transaction import Transaction

VALID_CONDITIONS = {"new", "good", "fair", "poor", "damaged"}
VALID_STATUSES = {"available", "issued", "under_repair", "retired"}

class ValidationError(ValueError):
    pass

class AssetStateError(RuntimeError):
    pass

def validate_date(value: str, label: str) -> str:
    datetime.strptime(value.strip(), "%Y-%m-%d")
    return value.strip()

@dataclass
class Asset:
    asset_id: str
    name: str
    category: str
    purchase_date: str
    condition: str = "good"
    status: str = "available"
    active_transaction: Transaction | None = None
    history: list[Transaction] = field(default_factory=list)

    def __post_init__(self):
        if not self.asset_id.strip() or not self.name.strip() or not self.category.strip():
            raise ValidationError("Asset ID, name, and category are required.")
        self.asset_id = self.asset_id.strip().upper()
        self.name = self.name.strip()
        self.category = self.category.strip()
        self.purchase_date = validate_date(self.purchase_date, "Purchase date")
        self.condition = self.condition.strip().lower()
        self.status = self.status.strip().lower()
        if self.condition not in VALID_CONDITIONS:
            raise ValidationError(f"Invalid condition: {self.condition}")
        if self.status not in VALID_STATUSES:
            raise ValidationError(f"Invalid status: {self.status}")

    def to_dict(self) -> dict:
        return {
            "asset_id": self.asset_id,
            "name": self.name,
            "category": self.category,
            "purchase_date": self.purchase_date,
            "condition": self.condition,
            "status": self.status,
            "active_transaction": self.active_transaction.to_dict() if self.active_transaction else None,
            "history": [t.to_dict() for t in self.history],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Asset":
        active = Transaction.from_dict(data["active_transaction"]) if data.get("active_transaction") else None
        hist = [Transaction.from_dict(x) for x in data.get("history", [])]
        return cls(
            asset_id=data["asset_id"],
            name=data["name"],
            category=data["category"],
            purchase_date=data["purchase_date"],
            condition=data.get("condition", "good"),
            status=data.get("status", "available"),
            active_transaction=active,
            history=hist,
        )

    def __str__(self) -> str:
        info = f"{self.asset_id} | {self.name} [{self.category}] | status={self.status} | cond={self.condition}"
        if self.active_transaction:
            info += f" | borrower={self.active_transaction.borrower_name} (due {self.active_transaction.expected_return_date})"
        return info
