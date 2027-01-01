#!/usr/bin/env python3
"""把 source/parts/part-*.txt 拼回单文件 oc-atelier.html。

每个 part 文件的行首都是 "0001 | " 形式的行号，拼接时会去掉。
用法： python3 build.py
"""
import glob
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PARTS = sorted(glob.glob(os.path.join(BASE, "source", "parts", "part-*.txt")))
OUT = os.path.join(BASE, "oc-atelier.html")

LINE_PREFIX = re.compile(r"^\s*\d{1,4}\s\|\s?")


def main():
    if not PARTS:
        sys.exit("找不到 source/parts/part-*.txt")

    lines = []
    for p in PARTS:
        with open(p, encoding="utf-8") as f:
            for raw in f:
                lines.append(LINE_PREFIX.sub("", raw.rstrip("\n").rstrip("\r")))

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
        if not lines[-1].endswith("\n"):
            f.write("\n")

    print("wrote", OUT, "-", len(lines), "lines")


if __name__ == "__main__":
    main()
