"""Reset and regenerate the LATCH synthetic dataset deterministically, then validate it."""

from __future__ import annotations

import sys
from pathlib import Path

from generate_dataset import DEFAULT_SEED, generate_all
from validate_dataset import load_json, validate_dataset


def main() -> None:
    dataset_dir = Path(__file__).resolve().parent.parent
    manifest = generate_all(dataset_dir, seed=DEFAULT_SEED)
    ok, errors, stats = validate_dataset(dataset_dir, check_reproducibility=True)
    if ok:
        mpath = dataset_dir / "manifest.json"
        m = load_json(mpath)
        m["validation_status"] = "PASSED"
        import json
        with mpath.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(m, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        print(f"Reset and validated dataset v{manifest['dataset_version']} cleanly: {stats}")
        sys.exit(0)
    print("Dataset reset FAILED validation:")
    for err in errors:
        print(f" - {err}")
    sys.exit(1)


if __name__ == "__main__":
    main()
