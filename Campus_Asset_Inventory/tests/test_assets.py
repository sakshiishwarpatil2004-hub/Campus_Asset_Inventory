import os
import tempfile
import unittest
from pathlib import Path
from models.asset import AssetStateError, ValidationError
from services.asset_service import AssetService
from storage.json_storage import JsonStorage, StorageError

class TestAssets(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "assets.json"
        self.svc = AssetService(JsonStorage(self.db))

    def tearDown(self):
        try:
            os.chmod(self.db, 0o644)
        except OSError:
            pass
        self.tmp.cleanup()

    def test_crud_issue_return_and_block_delete(self):
        self.svc.create_asset("L-1", "Laptop", "Laptop", "2025-01-10")
        self.svc.issue_asset("L-1", "Asha", "2026-12-01", "2026-12-10")
        with self.assertRaises(AssetStateError):
            self.svc.delete_asset("L-1")
        self.svc.return_asset("L-1", "2026-12-08")
        self.svc.delete_asset("L-1")
        self.assertEqual(self.svc.list_assets(), [])

    def test_validation_and_corrupt_json(self):
        with self.assertRaises(ValidationError):
            self.svc.create_asset("", "Bad", "Kit", "bad-date")
        self.db.write_text("{broken", encoding="utf-8")
        with self.assertRaises(StorageError):
            self.svc.list_assets()

if __name__ == "__main__":
    unittest.main()
