import json
import os
import tempfile
from pathlib import Path
from models.asset import Asset

class StorageError(Exception):
    pass

class JsonStorage:
    def __init__(self, path: str | Path = "assets.json"):
        self.path = Path(path)

    def ensure_file(self) -> None:
        if not self.path.exists():
            self.save([])

    def load(self) -> list[Asset]:
        if not self.path.exists():
            self.ensure_file()
            return []
        try:
            raw = self.path.read_text(encoding="utf-8")
        except OSError as exc:
            raise StorageError(f"Cannot read {self.path}: {exc}") from exc
        if not raw.strip():
            raise StorageError(f"{self.path} is empty.")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise StorageError(f"Malformed JSON in {self.path}: {exc}") from exc
        if not isinstance(data, dict) or not isinstance(data.get("assets"), list):
            raise StorageError(f"Invalid structure in {self.path}.")
        return [Asset.from_dict(item) for item in data["assets"]]

    def save(self, assets: list[Asset]) -> None:
        payload = {"assets": [a.to_dict() for a in assets]}
        content = json.dumps(payload, indent=2) + "\n"
        tmp_name = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=self.path.parent, delete=False) as tf:
                tmp_name = tf.name
                tf.write(content)
                tf.flush()
                os.fsync(tf.fileno())
            os.replace(tmp_name, self.path)
        except OSError as exc:
            if tmp_name and os.path.exists(tmp_name):
                try:
                    os.remove(tmp_name)
                except OSError:
                    pass
            raise StorageError(f"Cannot write {self.path}: {exc}") from exc
