from urllib.parse import unquote


def normalize(value: str) -> str:
    if not isinstance(value, str):
        return ""

    # 1. URL Decode (Örn: %27 -> ')
    decoded = unquote(value)

    # 2. Küçük harfe çevirme
    lowered = decoded.lower()

    # 3. Fazla boşlukları temizleyip tek boşluğa düşürme (Örn: OR    1=1 -> or 1=1)
    normalized_spaces = " ".join(lowered.split())

    return normalized_spaces