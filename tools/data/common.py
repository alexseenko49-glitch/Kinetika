"""Shared helpers for the asset generators."""
import json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / "src/main/resources"
ASSETS = RES / "assets/kinetika"
DATA = RES / "data/kinetika"


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def clean(*dirs):
    for d in dirs:
        shutil.rmtree(d, ignore_errors=True)


def k(name):
    return name if ":" in name or name.startswith("#") else "kinetika:" + name
