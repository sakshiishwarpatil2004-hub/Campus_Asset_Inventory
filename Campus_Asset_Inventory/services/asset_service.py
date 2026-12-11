from models.asset import Asset, AssetStateError, ValidationError
from models.transaction import Transaction
from storage.json_storage import JsonStorage

class AssetService:
    def __init__(self, storage: JsonStorage):
        self.storage = storage

    def _get(self, assets: list[Asset], asset_id: str) -> Asset:
        aid = asset_id.strip().upper()
        for a in assets:
            if a.asset_id == aid:
                return a
        raise KeyError(f"Asset '{aid}' not found.")

    def create_asset(self, asset_id: str, name: str, category: str, purchase_date: str, condition: str = "good") -> Asset:
        assets = self.storage.load()
        aid = asset_id.strip().upper()
        if any(a.asset_id == aid for a in assets):
            raise ValidationError(f"Duplicate asset ID '{aid}'.")
        asset = Asset(aid, name, category, purchase_date, condition=condition, status="available")
        assets.append(asset)
        self.storage.save(assets)
        return asset

    def list_assets(self) -> list[Asset]:
        return self.storage.load()

    def search_assets(self, query: str = "") -> list[Asset]:
        q = query.strip().lower()
        assets = self.storage.load()
        if not q:
            return assets
        return [a for a in assets if q in a.asset_id.lower() or q in a.name.lower() or q in a.category.lower() or q in a.status.lower()]

    def update_asset(self, asset_id: str, name: str | None = None, category: str | None = None, condition: str | None = None, status: str | None = None) -> Asset:
        assets = self.storage.load()
        asset = self._get(assets, asset_id)
        new_status = status.strip().lower() if status else asset.status
        if asset.status == "issued" and new_status != "issued":
            raise AssetStateError(f"Asset '{asset.asset_id}' is issued; return it first.")
        updated = Asset(
            asset_id=asset.asset_id,
            name=name.strip() if name else asset.name,
            category=category.strip() if category else asset.category,
            purchase_date=asset.purchase_date,
            condition=condition.strip().lower() if condition else asset.condition,
            status=new_status,
            active_transaction=asset.active_transaction,
            history=list(asset.history),
        )
        for i, item in enumerate(assets):
            if item.asset_id == asset.asset_id:
                assets[i] = updated
                break
        self.storage.save(assets)
        return updated

    def delete_asset(self, asset_id: str) -> None:
        assets = self.storage.load()
        asset = self._get(assets, asset_id)
        if asset.status == "issued":
            raise AssetStateError(f"Cannot delete '{asset.asset_id}' because it is currently issued.")
        self.storage.save([a for a in assets if a.asset_id != asset.asset_id])

    def issue_asset(self, asset_id: str, borrower_name: str, issue_date: str, expected_return_date: str) -> Asset:
        assets = self.storage.load()
        asset = self._get(assets, asset_id)
        if asset.status != "available":
            raise AssetStateError(f"Asset '{asset.asset_id}' is '{asset.status}' and not available.")
        tx = Transaction(asset.asset_id, borrower_name, issue_date, expected_return_date)
        asset.active_transaction = tx
        asset.status = "issued"
        self.storage.save(assets)
        return asset

    def return_asset(self, asset_id: str, returned_date: str) -> Asset:
        assets = self.storage.load()
        asset = self._get(assets, asset_id)
        if asset.status != "issued" or not asset.active_transaction:
            raise AssetStateError(f"Asset '{asset.asset_id}' is not issued.")
        done_tx = asset.active_transaction.with_return(returned_date)
        asset.history.append(done_tx)
        asset.active_transaction = None
        asset.status = "available"
        self.storage.save(assets)
        return asset
