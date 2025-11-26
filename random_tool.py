from server import mcp
import secrets
import uuid
from typing import Any, Dict


def random_uuid() -> str:
    """
    Generate a random UUID4 as a hex string.

    Returns:
        A UUID v4 string.
    """
    return str(uuid.uuid4())


def random_token(hex_bytes: int = 32) -> str:
    """
    Generate a cryptographically secure random token.

    Args:
        hex_bytes: Number of random bytes to generate (default 32).

    Returns:
        Hex string representing secure random bytes.
    """
    return secrets.token_hex(hex_bytes)


@mcp.tool()
def random_data(kind: str = "uuid", length: int = 32) -> Dict[str, Any]:
    """
    Generate random data: uuid, token, number, string.

    Args:
        kind: One of ["uuid", "token", "number", "hex"].
        length: For token/hex: number of bytes; for number: upper bound for randint.

    Returns:
        Dictionary containing the generated value and metadata.

    Semantic description:
        Useful for tests, creating identifiers, or generating secure secrets.
    """
    kind = kind.lower()
    if kind == "uuid":
        return {"kind": "uuid", "value": random_uuid()}
    if kind == "token":
        return {"kind": "token", "value": random_token(length)}
    if kind == "hex":
        return {"kind": "hex", "value": secrets.token_hex(length)}
    if kind == "number":
        # length is treated as upper bound
        value = secrets.randbelow(max(2, length))
        return {"kind": "number", "value": value}
    raise ValueError("Unsupported random data kind. Choose uuid/token/number/hex.")

