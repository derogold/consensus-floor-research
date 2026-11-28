"""Deterministically assemble and verify a DeroGold private snapshot package.

The caller supplies trusted source identities and complete manifest metadata.
Sources are never modified. The destination must not already exist.
"""
import argparse, hashlib, json, os, shutil, subprocess
from pathlib import Path

from compress_fixed_stream import compress
from decode_consensus_record import decode as decode_consensus
from encode_manifest import encode
from stream_logical_root import DOMAIN, state_header
from verify_private_package import verify_package


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def pack_consensus(source, root, expected_hash, anchor_height):
    source = Path(source)
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError("consensus source identity")
    decode_consensus(data, anchor_height)
    root.mkdir(mode=0o700)
    packed = root / "consensus-000000.bin.zst"
    with packed.open("xb") as out:
        subprocess.run(["zstd", "-q", "-3", "-T1", "-c"], input=data, stdout=out, check=True)
    return [{"index": 0, "path": "consensus/" + packed.name, "records": 1,
             "uncompressed_bytes": len(data), "compressed_bytes": packed.stat().st_size,
             "logical_hash": expected_hash, "compressed_hash": file_hash(packed)}]


def assemble(config_path):
    config_path = Path(config_path).resolve(strict=True)
    config = json.loads(config_path.read_text())
    destination = Path(config["destination"])
    destination.mkdir(mode=0o700)
    if any(destination.iterdir()):
        raise ValueError("destination is not empty")
    metadata = config["manifest"]
    sources = config["sources"]
    expected = config["expected_sha256"]
    counts = {"outputs": metadata["output_count"], "key-images": metadata["key_image_count"]}
    all_chunks = []
    for section, kind in (("outputs", 1), ("key-images", 2)):
        receipt = compress(sources[section], destination / section, section,
                           counts[section], expected[section], config.get("records_per_chunk", 1000000))
        for item in receipt["chunks"]:
            item = dict(item); item["type"] = kind; item["path"] = section + "/" + item["path"]
            all_chunks.append(item)
    consensus_chunks = pack_consensus(sources["consensus"], destination / "consensus",
                                      expected["consensus"], metadata["anchor_height"])
    for item in consensus_chunks:
        item["type"] = 3
    all_chunks.extend(consensus_chunks)
    digest = hashlib.sha256(DOMAIN + state_header(metadata))
    for section in ("outputs", "key-images", "consensus"):
        with Path(sources[section]).open("rb") as stream:
            for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
                digest.update(block)
    logical_root = digest.hexdigest()
    manifest = encode(metadata, all_chunks, logical_root)
    (destination / "manifest.bin").write_bytes(manifest)
    trusted = {"identity": {k: metadata[k] for k in ("network", "genesis_hash", "anchor_height", "anchor_hash")},
               "expected_root": logical_root, "expected_consensus_hash": expected["consensus"]}
    (destination / "trusted-inputs.json").write_text(json.dumps(trusted, indent=2, sort_keys=True) + "\n")
    observed = verify_package(destination, "manifest.bin", trusted["identity"], logical_root, expected["consensus"])
    receipt = {"status": "PASS deterministic assembly and full package verification",
               "logical_root": logical_root, "manifest_sha256": hashlib.sha256(manifest).hexdigest(),
               "source_sha256": expected, "counts": counts | {"consensus": 1},
               "chunk_count": len(all_chunks), "verification": observed}
    (destination / "assembly-receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    os.sync()
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    args = parser.parse_args()
    print(json.dumps(assemble(args.config), sort_keys=True))
