"""The periodic table, read from the same file as the game."""
from common import RES

TABLE = []
for _line in (RES / "kinetika_elements.txt").read_text(encoding="utf-8").splitlines():
    if not _line.startswith("#"):
        _c = _line.split()
        TABLE.append({"n": int(_c[0]), "symbol": _c[1], "id": "element_" + _c[2], "mass": _c[3], "category": _c[4], "color": _c[5], "en": _c[6], "ru": _c[7]})
SYMBOL = {e["symbol"]: e["id"] for e in TABLE}
