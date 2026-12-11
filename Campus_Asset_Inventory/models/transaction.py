from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Transaction:
    asset_id: str
    borrower_name: str
    issue_date: str
    expected_return_date: str
    returned_date: str | None = None

    def __post_init__(self):
        if not self.asset_id.strip() or not self.borrower_name.strip():
            raise ValueError("Asset ID and borrower name are required.")
        datetime.strptime(self.issue_date.strip(), "%Y-%m-%d")
        datetime.strptime(self.expected_return_date.strip(), "%Y-%m-%d")
        if self.returned_date:
            datetime.strptime(self.returned_date.strip(), "%Y-%m-%d")

    def with_return(self, returned_date: str) -> "Transaction":
        datetime.strptime(returned_date.strip(), "%Y-%m-%d")
        return Transaction(
            asset_id=self.asset_id,
            borrower_name=self.borrower_name,
            issue_date=self.issue_date,
            expected_return_date=self.expected_return_date,
            returned_date=returned_date.strip(),
        )

    def to_dict(self) -> dict:
        return {
            "asset_id": self.asset_id,
            "borrower_name": self.borrower_name,
            "issue_date": self.issue_date,
            "expected_return_date": self.expected_return_date,
            "returned_date": self.returned_date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(
            asset_id=data["asset_id"],
            borrower_name=data["borrower_name"],
            issue_date=data["issue_date"],
            expected_return_date=data["expected_return_date"],
            returned_date=data.get("returned_date"),
        )

    def __str__(self) -> str:
        state = f"returned {self.returned_date}" if self.returned_date else f"due {self.expected_return_date}"
        return f"{self.asset_id} -> {self.borrower_name} (issued {self.issue_date}, {state})"
