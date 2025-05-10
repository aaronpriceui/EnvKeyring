
import base64
from typing import Union

def seal(data: Union[str, bytes]) -> str:
    b = data.encode() if isinstance(data, str) else data
    return base64.urlsafe_b64encode(b).decode()

def open_seal(token: str) -> str:
    return base64.urlsafe_b64decode(token.encode()).decode()
