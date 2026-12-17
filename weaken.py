#!/usr/bin/env python3
"""Mark required dylib load commands as weak so iOS < 14 can launch the app."""
import struct, sys

LC_LOAD_DYLIB = 0x0C
LC_LOAD_WEAK_DYLIB = 0x80000018

def main():
    if len(sys.argv) < 3:
        sys.exit("usage: weaken_dylib.py <binary> <LibraryName> [LibraryName ...]")
    path, targets = sys.argv[1], [t.encode() for t in sys.argv[2:]]
    d = bytearray(open(path, "rb").read())
    magic, = struct.unpack_from("<I", d, 0)
    if magic != 0xfeedfacf:
        sys.exit("Not a thin 64-bit Mach-O. Run: llvm-lipo -thin arm64 -output out in")
    ncmds, = struct.unpack_from("<I", d, 16)
    off, patched = 32, 0
    for _ in range(ncmds):
        cmd, size = struct.unpack_from("<II", d, off)
        if cmd == LC_LOAD_DYLIB and any(t in d[off:off+size] for t in targets):
            struct.pack_into("<I", d, off, LC_LOAD_WEAK_DYLIB)
            patched += 1
            print("weakened load command at", hex(off))
        off += size
    open(path, "wb").write(d)
    print(f"done, {patched} patched")

if __name__ == "__main__":
    main()
