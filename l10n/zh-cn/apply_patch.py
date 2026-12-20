#!/usr/bin/env python3
"""Reproducible PS5VR v1.4.13 v3 binary patcher.

Self-contained: verifies original eboot.bin SHA-256, applies exact NUL-bounded
in-place .rodata replacements from patch_manifest.json, recomputes the FSELF
container SHA-256 digest at extended_at + 0x20 (0x510), and writes output.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import struct
import sys
import zlib
from typing import List, Tuple

MAGIC_MAIN = 0x1D3D154F
MAGIC_ALT = 0xEEF51454
CONTAINER_HEADER_SIZE = 0x20
SEGMENT_ENTRY_SIZE = 0x20
EXTENDED_INFO_SIZE = 0x40
ELF_HEADER_SIZE = 0x40
ELF_PHDR_SIZE = 0x38
PT_VERSION_RECORDS = 0x6FFFFF01
SEG_ENCRYPTED = 0x2
SEG_COMPRESSED = 0x8
SEG_BLOCKED = 0x800


def align_up(value: int, alignment: int) -> int:
    return (value + alignment - 1) & ~(alignment - 1)


def recompute_fself_digest(buf: bytearray) -> Tuple[int, bytes, bytes, int]:
    magic = struct.unpack_from("<I", buf, 0)[0]
    if magic not in (MAGIC_MAIN, MAGIC_ALT):
        raise ValueError(f"unsupported FSELF magic: 0x{magic:08x}")
    header_size = struct.unpack_from("<H", buf, 0x0C)[0]
    seg_count = struct.unpack_from("<H", buf, 0x18)[0]
    table_end = CONTAINER_HEADER_SIZE + seg_count * SEGMENT_ENTRY_SIZE
    segments = [
        struct.unpack_from("<QQQQ", buf, CONTAINER_HEADER_SIZE + i * SEGMENT_ENTRY_SIZE)
        for i in range(seg_count)
    ]
    ph_count = struct.unpack_from("<H", buf, table_end + 0x38)[0]
    elf_headers_size = ELF_HEADER_SIZE + ph_count * ELF_PHDR_SIZE
    elf_headers = bytes(buf[table_end : table_end + elf_headers_size])
    phdrs = [
        struct.unpack_from("<IIQQQQQQ", elf_headers, ELF_HEADER_SIZE + i * ELF_PHDR_SIZE)
        for i in range(ph_count)
    ]
    extended_at = align_up(table_end + elf_headers_size, 0x10)
    if extended_at + EXTENDED_INFO_SIZE > header_size:
        raise ValueError("missing extended info header")
    digest_offset = extended_at + 0x20
    old_digest = bytes(buf[digest_offset : digest_offset + 0x20])

    output_size = len(elf_headers)
    for ph in phdrs:
        output_size = max(output_size, ph[2] + ph[5])
    elf = bytearray(output_size)
    data_len = len(buf)
    for fl, off, fsz, _msz in segments:
        if not (fl & SEG_BLOCKED):
            continue
        if fl & SEG_ENCRYPTED:
            raise ValueError("encrypted segment unsupported")
        sid = (fl >> 20) & 0xFFF
        if sid >= len(phdrs):
            continue
        ph = phdrs[sid]
        stored = bytes(buf[off : off + fsz])
        if fl & SEG_COMPRESSED:
            payload = None
            for wb in (zlib.MAX_WBITS, -zlib.MAX_WBITS):
                try:
                    tmp = zlib.decompress(stored, wb)
                    if len(tmp) == ph[5]:
                        payload = tmp
                        break
                except zlib.error:
                    pass
            if payload is None:
                raise ValueError("segment inflate failed")
        else:
            payload = stored
        cpy = min(len(payload), ph[5])
        elf[ph[2] : ph[2] + cpy] = payload[:cpy]

    for ph in phdrs:
        if ph[0] == PT_VERSION_RECORDS and ph[5] > 0 and ph[2] + ph[5] <= output_size:
            tail = max((off + fsz for _fl, off, fsz, _msz in segments if off + fsz <= data_len), default=0)
            if tail + ph[5] <= data_len:
                elf[ph[2] : ph[2] + ph[5]] = buf[tail : tail + ph[5]]
            break
    elf[: len(elf_headers)] = elf_headers
    new_digest = hashlib.sha256(elf).digest()
    buf[digest_offset : digest_offset + 0x20] = new_digest
    return digest_offset, old_digest, new_digest, output_size


def main() -> int:
    ap = argparse.ArgumentParser(description="Apply PS5VR v1.4.13 v3 Chinese binary patch")
    ap.add_argument("--orig", required=True, help="Original v1.4.13 eboot.bin")
    ap.add_argument("--manifest", required=True, help="patch_manifest.json")
    ap.add_argument("--out", required=True, help="Output patched eboot_zh.bin")
    args = ap.parse_args()

    with open(args.orig, "rb") as f:
        orig_bytes = f.read()
    orig_sha = hashlib.sha256(orig_bytes).hexdigest()

    with open(args.manifest, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    expected_sha = manifest.get("base_eboot_sha256")
    if expected_sha and orig_sha != expected_sha:
        print(f"ERROR: orig SHA-256 mismatch: got {orig_sha}, expected {expected_sha}", file=sys.stderr)
        return 1
    expected_size = manifest.get("base_eboot_size")
    if expected_size and len(orig_bytes) != expected_size:
        print(f"ERROR: orig size mismatch: got {len(orig_bytes)}, expected {expected_size}", file=sys.stderr)
        return 1

    buf = bytearray(orig_bytes)
    entries: List[dict] = manifest["entries"]
    patched_slots = 0
    for e in entries:
        en_b = e["en"].encode("utf-8")
        zh_b = e["zh"].encode("utf-8")
        max_b = e["max_bytes"]
        if len(en_b) != max_b:
            raise ValueError(f"id={e['id']}: en len {len(en_b)} != max_bytes {max_b}")
        if len(zh_b) > max_b:
            raise ValueError(f"id={e['id']}: zh len {len(zh_b)} > max_bytes {max_b}")
        if b"\x00" in zh_b:
            raise ValueError(f"id={e['id']}: zh contains NUL byte")
        offsets = e["offsets"] if "offsets" in e else [e["offset"]]
        padded = zh_b + b"\x00" * (max_b - len(zh_b))
        for off in offsets:
            if buf[off : off + max_b] != en_b:
                raise ValueError(f"id={e['id']} @0x{off:x}: original bytes mismatch")
            if buf[off + max_b : off + max_b + 1] != b"\x00":
                raise ValueError(f"id={e['id']} @0x{off:x}: missing trailing NUL")
            if off > 0 and buf[off - 1 : off] != b"\x00":
                raise ValueError(f"id={e['id']} @0x{off:x}: missing leading NUL")
            buf[off : off + max_b] = padded
            patched_slots += 1

    digest_off, old_dig, new_dig, elf_sz = recompute_fself_digest(buf)
    diff_bytes = sum(1 for a, b in zip(orig_bytes, buf) if a != b)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "wb") as f:
        f.write(buf)
    out_sha = hashlib.sha256(buf).hexdigest()

    print(f"Patched entries      : {len(entries)} ({patched_slots} .rodata slot(s))")
    print(f"Total changed bytes  : {diff_bytes} (incl. 32B FSELF digest)")
    print(f"Reconstructed ELF sz : {elf_sz}")
    print(f"FSELF digest @0x{digest_off:x}:")
    print(f"  old = {old_dig.hex()}")
    print(f"  new = {new_dig.hex()}")
    print(f"Base eboot SHA-256   : {orig_sha}")
    print(f"Output eboot SHA-256 : {out_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
