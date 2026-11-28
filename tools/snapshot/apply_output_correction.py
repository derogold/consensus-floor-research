"""Apply reviewed provenance patches to a NEW copy; never edit the source."""
import argparse
import json
import shutil


def apply(source, destination, patches):
    seen = set()
    with open(source, "rb") as src:
        for p in patches:
            n = p["record"]
            before, after = (bytes.fromhex(p[k]) for k in ("before", "after"))
            if (type(n) is not int or n < 0 or n in seen or p["offset"] != 94*n
                    or len(before) != 94 or len(after) != 94 or before == after
                    or before[:8] != b"DGOUT001" or before[:52] != after[:52]
                    or before[84:] != after[84:]):
                raise ValueError("invalid provenance patch")
            seen.add(n)
            src.seek(94*n)
            if src.read(94) != before:
                raise ValueError("source record differs from manifest")
        src.seek(0)
        with open(destination, "xb") as dst:
            shutil.copyfileobj(src, dst, 8 << 20)
            for p in patches:
                dst.seek(p["offset"])
                dst.write(bytes.fromhex(p["after"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "destination", "manifest"):
        parser.add_argument(name)
    args = parser.parse_args()
    with open(args.manifest) as f:
        apply(args.source, args.destination, json.load(f)["patches"])
