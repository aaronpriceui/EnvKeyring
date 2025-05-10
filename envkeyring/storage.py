
from pathlib import Path
import json
from typing import Dict, Any

class FileStorage:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({})

    def _read(self) -> Dict[str, Any]:
        try:
            return json.loads(self.path.read_text() or '{}')
        except json.JSONDecodeError:
            return {}

    def _write(self, data: Dict[str, Any]):
        self.path.write_text(json.dumps(data, indent=2))

    def get(self, ns: str, key: str) -> Any:
        return self._read().get(ns, {}).get(key)

    def set(self, ns: str, key: str, value: Any):
        data = self._read()
        data.setdefault(ns, {})[key] = value
        self._write(data)

    def delete(self, ns: str, key: str):
        data = self._read()
        if ns in data and key in data[ns]:
            del data[ns][key]
            if not data[ns]:
                del data[ns]
            self._write(data)

    def list_ns(self):
        return sorted(self._read().keys())

    def list_keys(self, ns: str):
        return sorted(self._read().get(ns, {}).keys())
