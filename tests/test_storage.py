
from envkeyring.storage import FileStorage
from pathlib import Path

def test_roundtrip(tmp_path: Path):
    f = tmp_path/"secrets.json"
    s = FileStorage(f)
    s.set('ns','k','v')
    assert s.get('ns','k') == 'v'
    s.delete('ns','k')
    assert s.get('ns','k') is None
