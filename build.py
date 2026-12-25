"""Generate the public table and static site from reviewed records."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "hardware-database"
FIELDS = set("chassis ecu navigation hwel btld swfl source note reference".split())


def validate(r):
    if set(r) != FIELDS:
        raise ValueError("Unexpected or missing fields")
    for field in ("hwel", "btld"):
        if not re.fullmatch(r"[A-F0-9]{8}-\d{3}\.\d{3}\.\d{3}", r[field]):
            raise ValueError(field)
    for field in ("chassis", "ecu", "navigation"):
        if not re.fullmatch("[A-Za-z0-9 _-]{1,16}", r[field]):
            raise ValueError(field)
    for field in ("source", "reference"):
        if not re.fullmatch(r"https://[A-Za-z0-9./_#?=&%-]+", r[field]):
            raise ValueError(field)
    if not isinstance(r["note"], str) or len(r["note"]) > 300:
        raise ValueError("note")
    for key, version in r["swfl"].items():
        if not re.fullmatch("[A-F0-9]{8}", key) or not re.fullmatch(r"\d{3}\.\d{3}\.\d{3}", version):
            raise ValueError(key)
    return r


def build():
    records = [validate(json.loads(f.read_text())) for f in sorted(DB.glob("*.json"))]
    table = ["# Reported units", "", "| Chassis | ECU | Navigation | HWEL | BTLD | SWFL count |",
             "|---|---|---|---|---|---|"]
    for r in records:
        table.append("| [{chassis}]({source}) | {ecu} | {navigation} | {hwel} | {btld} | ".format(**r)
                     + str(len(r["swfl"])) + " |")
    for r in records:
        table += ["", "## {chassis} · {hwel}".format(**r), "", "[Evidence]({reference})".format(**r),
                  "", "| SWFL | Version |", "|---|---|"]
        table.extend(f"| {k} | {v} |" for k,v in sorted(r["swfl"].items()))
    (DB / "README.md").write_text("\n".join(table)+"\n")
    template = (ROOT / "website/index.html").read_text()
    payload = json.dumps(records, ensure_ascii=True).replace("<", r"\u003c")
    (ROOT / "docs/index.html").write_text(template.replace("/*DATA*/[]", payload))


if __name__ == "__main__":
    build()
