#!/usr/bin/env python3
"""FSELF container parser, ELF reconstructor, and digest recomputer.

Mirrors app/tools/native-app/self_container.cpp parse() / extract() / sign().
"""
from __future__ import annotations

import hashlib
import struct
import sys
import zlib
from dataclasses import dataclass
from typing import List, Tuple

MAGIC_MAIN = 0x1D3D154F
MAGIC_ALT = 0xEEF51454

CONTAINER_HEADER_SIZE = 0x20
SEGMENT_ENTRY_SIZE = 0x20
EXTENDED_INFO_SIZE = 0x40
ELF_HEADER_SIZE = 0x40
ELF_PHDR_SIZE = 0x38

PT_LOAD = 0x00000001
PT_VERSION_RECORDS = 0x6FFFFF01

SEG_ENCRYPTED = 0x2
SEG_COMPRESSED = 0x8
SEG_BLOCKED = 0x800


def align_up(value: int, alignment: int) -> int:
    return (value + alignment - 1) & ~(alignment - 1)


@dataclass
class Segment:
    flags: int
    file_offset: int
    file_size: int
    mem_size: int

    @property
    def blocked(self) -> bool:
        return bool(self.flags & SEG_BLOCKED)

    @property
    def encrypted(self) -> bool:
        return bool(self.flags & SEG_ENCRYPTED)

    @property
    def compressed(self) -> bool:
        return bool(self.flags & SEG_COMPRESSED)

    @property
    def seg_id(self) -> int:
        return (self.flags >> 20) & 0xFFF


@dataclass
class Phdr:
    p_type: int
    p_flags: int
    p_offset: int
    p_vaddr: int
    p_paddr: int
    p_filesz: int
    p_memsz: int
    p_align: int


@dataclass
class FselfInfo:
    magic: int
    header_size: int
    meta_size: int
    declared_file_size: int
    segments: List[Segment]
    elf_headers: bytes
    phdrs: List[Phdr]
    extended_at: int
    digest_offset: int
    stored_digest: bytes


def parse_fself(data: bytes | bytearray | memoryview) -> FselfInfo:
    if len(data) < CONTAINER_HEADER_SIZE:
        raise ValueError("input too small for FSELF header")
    magic = struct.unpack_from("<I", data, 0)[0]
    if magic not in (MAGIC_MAIN, MAGIC_ALT):
        raise ValueError(f"unsupported FSELF magic: 0x{magic:08x}")
    header_size, meta_size = struct.unpack_from("<HH", data, 0x0C)
    declared_file_size = struct.unpack_from("<Q", data, 0x10)[0]
    seg_count = struct.unpack_from("<H", data, 0x18)[0]

    table_end = CONTAINER_HEADER_SIZE + seg_count * SEGMENT_ENTRY_SIZE
    if table_end > len(data):
        raise ValueError("segment table overruns input")

    segments: List[Segment] = []
    for i in range(seg_count):
        fl, off, fsz, msz = struct.unpack_from("<QQQQ", data, CONTAINER_HEADER_SIZE + i * SEGMENT_ENTRY_SIZE)
        segments.append(Segment(fl, off, fsz, msz))

    if table_end + ELF_HEADER_SIZE > len(data):
        raise ValueError("missing ELF header in container")
    elf_magic = struct.unpack_from("<I", data, table_end)[0]
    if elf_magic != 0x464C457F:
        raise ValueError(f"invalid inner ELF magic: 0x{elf_magic:08x}")

    ph_count = struct.unpack_from("<H", data, table_end + 0x38)[0]
    elf_headers_size = ELF_HEADER_SIZE + ph_count * ELF_PHDR_SIZE
    if table_end + elf_headers_size > len(data):
        raise ValueError("ELF program header table overruns input")
    elf_headers = bytes(data[table_end : table_end + elf_headers_size])

    phdrs: List[Phdr] = []
    for i in range(ph_count):
        at = ELF_HEADER_SIZE + i * ELF_PHDR_SIZE
        phdrs.append(Phdr(*struct.unpack_from("<IIQQQQQQ", elf_headers, at)))

    extended_at = align_up(table_end + elf_headers_size, 0x10)
    if extended_at + EXTENDED_INFO_SIZE > header_size or extended_at + EXTENDED_INFO_SIZE > len(data):
        raise ValueError("container has no extended info / digest slot")
    digest_offset = extended_at + 0x20
    stored_digest = bytes(data[digest_offset : digest_offset + 0x20])

    return FselfInfo(
        magic=magic,
        header_size=header_size,
        meta_size=meta_size,
        declared_file_size=declared_file_size,
        segments=segments,
        elf_headers=elf_headers,
        phdrs=phdrs,
        extended_at=extended_at,
        digest_offset=digest_offset,
        stored_digest=stored_digest,
    )


def _inflate_segment(raw: bytes, expected: int) -> bytes:
    for wbits in (zlib.MAX_WBITS, -zlib.MAX_WBITS):
        try:
            out = zlib.decompress(raw, wbits)
            if len(out) == expected:
                return out
        except zlib.error:
            pass
    raise ValueError(f"failed to inflate segment to expected size {expected}")


def extract_elf(data: bytes | bytearray | memoryview) -> bytes:
    info = parse_fself(data)
    output_size = len(info.elf_headers)
    for ph in info.phdrs:
        end = ph.p_offset + ph.p_filesz
        if end > output_size:
            output_size = end

    out = bytearray(output_size)
    data_len = len(data)
    for seg in info.segments:
        if not seg.blocked:
            continue
        if seg.encrypted:
            raise ValueError("encrypted segment cannot be extracted without key")
        if seg.seg_id >= len(info.phdrs):
            continue
        ph = info.phdrs[seg.seg_id]
        if seg.file_offset + seg.file_size > data_len:
            raise ValueError("container segment overruns input")
        stored = bytes(data[seg.file_offset : seg.file_offset + seg.file_size])
        payload = _inflate_segment(stored, ph.p_filesz) if seg.compressed else stored
        copy_sz = min(len(payload), ph.p_filesz)
        out[ph.p_offset : ph.p_offset + copy_sz] = payload[:copy_sz]

    # Version records trailer (PT_VERSION_RECORDS = 0x6fffff01)
    for ph in info.phdrs:
        if ph.p_type == PT_VERSION_RECORDS and ph.p_filesz > 0 and ph.p_offset + ph.p_filesz <= output_size:
            tail = 0
            for seg in info.segments:
                if seg.file_offset + seg.file_size <= data_len:
                    tail = max(tail, seg.file_offset + seg.file_size)
            if tail + ph.p_filesz <= data_len:
                out[ph.p_offset : ph.p_offset + ph.p_filesz] = data[tail : tail + ph.p_filesz]
            break

    out[: len(info.elf_headers)] = info.elf_headers
    return bytes(out)


def compute_digest(data: bytes | bytearray | memoryview) -> Tuple[FselfInfo, int, bytes]:
    info = parse_fself(data)
    elf = extract_elf(data)
    return info, len(elf), hashlib.sha256(elf).digest()


def recompute_and_write_digest(buf: bytearray) -> Tuple[bytes, bytes, int]:
    info, elf_len, new_digest = compute_digest(buf)
    old_digest = info.stored_digest
    buf[info.digest_offset : info.digest_offset + 0x20] = new_digest
    return old_digest, new_digest, elf_len


def get_rodata_segments(data: bytes | bytearray | memoryview) -> List[Tuple[int, int, int]]:
    """Return list of (fself_file_offset, file_size, phdr_index) for PT_LOAD PF_R (0x4) segments."""
    info = parse_fself(data)
    result: List[Tuple[int, int, int]] = []
    for seg in info.segments:
        if not seg.blocked or seg.compressed or seg.encrypted:
            continue
        if seg.seg_id >= len(info.phdrs):
            continue
        ph = info.phdrs[seg.seg_id]
        if ph.p_type == PT_LOAD and ph.p_flags == 0x4:
            result.append((seg.file_offset, seg.file_size, seg.seg_id))
    return result


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: fself_util.py <eboot.bin>", file=sys.stderr)
        return 2
    path = sys.argv[1]
    with open(path, "rb") as f:
        data = f.read()
    info, elf_len, calc = compute_digest(data)
    print(f"file_size={len(data)}")
    print(f"elf_reconstructed_size={elf_len}")
    print(f"extended_at=0x{info.extended_at:x} digest_offset=0x{info.digest_offset:x}")
    print(f"stored_digest={info.stored_digest.hex()}")
    print(f"calc_digest  ={calc.hex()}")
    print(f"match={info.stored_digest == calc}")
    for off, sz, sid in get_rodata_segments(data):
        print(f"rodata seg phdr[{sid}]: fself_off=0x{off:x} size={sz} (end=0x{off+sz:x})")
    return 0 if info.stored_digest == calc else 1


if __name__ == "__main__":
    raise SystemExit(main())
