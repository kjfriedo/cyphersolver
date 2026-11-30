"""Compare the immutable contributed Prince streams with separately transcribed AN witnesses.

Run from any directory; no network or external Python packages are required.
The output measures numeric agreement, not correctness of a whole decipherment.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "prince_family_tokens_f7_f10_f11_f12.tsv"
EXPECTED_SHA256 = "cbdc3d81cc45e29edc8f4cffc393ab7842e29c6a8e8b130db03d146879116c68"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def compare():
    actual_hash = hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        raise ValueError("Original contributed TSV changed; review its provenance before comparing")
    original = rows(ORIGINAL)
    witnesses = rows(HERE / "an400ap144_tokens.tsv")
    comparisons = []
    for folio, witness_id, key_variant in (
        ("f10r", "AN144-v184", "unlabelled"),
        ("f11r", "AN144-v181", "ancien"),
        ("f11r", "AN144-v181", "nouveau"),
    ):
        left = [r for r in original if r["folio"] == folio]
        if folio == "f11r":
            left = [r for r in left if r["note"].startswith(key_variant + " chiffre")]
        right = [r for r in witnesses if r["witness_id"] == witness_id and r["key_variant"] == key_variant]
        if len(left) != len(right) or not left:
            raise ValueError(f"Unaligned streams: {folio} / {witness_id} / {key_variant}")
        if [int(r["ordinal"]) for r in right] != list(range(1, len(right) + 1)):
            raise ValueError("Witness ordinals must be consecutive within each key variant")
        differences = [
            {"original_ordinal": int(a["ordinal"]), "variant_ordinal": int(b["ordinal"]),
             "original_code": a["code"], "archive_code": b["code"], "note": b["note"]}
            for a, b in zip(left, right) if a["code"] != b["code"]
        ]
        comparisons.append({"folio": folio, "witness_id": witness_id, "key_variant": key_variant,
                            "groups": len(left), "equal_groups": len(left) - len(differences),
                            "differences": differences})
    glosses = rows(HERE / "source_glosses.tsv")
    if len({(g["witness_id"], g["key_variant"], g["code"], g["location"]) for g in glosses}) != len(glosses):
        raise ValueError("Duplicate source-gloss evidence rows")
    scoped = {(g["witness_id"], g["key_variant"], g["code"]): g["gloss"] for g in glosses}
    f11_conflicts = []
    for r in original:
        if r["folio"] != "f11r":
            continue
        variant = "ancien" if r["note"].startswith("ancien chiffre") else "nouveau"
        gloss = scoped.get(("AN144-v181", variant, r["code"]))
        if gloss and r["value"] not in ("?", gloss):
            f11_conflicts.append({"ordinal": int(r["ordinal"]), "code": r["code"],
                                  "model_value": r["value"], "archive_gloss": gloss,
                                  "key_variant": variant})
    return {
        "date": "2026-11-30", "original_sha256": actual_hash,
        "original_groups_by_folio": dict(Counter(r["folio"] for r in original)),
        "comparisons": comparisons, "f11_model_anchor_conflicts": f11_conflicts,
        "scope": "Prince correspondence only; no values merged into Lasry's Emperor-Empress key or f12r",
        "f12_header_discrepancy": {"contributed_groups": sum(r["folio"] == "f12r" for r in original),
                                  "reported_header_groups": 133, "status": "unresolved"},
        "interpretation": "Numeric counterpart match with one running-line variant; not a new ciphertext-only solution",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write archive_comparison.json beside this script")
    args = parser.parse_args()
    result = compare()
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.write:
        (HERE / "archive_comparison.json").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
