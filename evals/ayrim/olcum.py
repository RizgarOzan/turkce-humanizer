#!/usr/bin/env python3
"""Tarayıcının ayrım gücünü ölçer: insan Türkçesinde yanlış alarm, yapay Türkçede tespit.

Kullanım:
    python evals/ayrim/olcum.py [--ayrinti]

`scripts/tara.py` ile aynı sayma kuralını kullanır (güçlü belirtiler her zaman,
zayıflar ancak üç ya da daha fazlaysa). Çıktı dört set için işaretlenen dosya
sayısı, ortalama bulgu ve eşik analizidir.
"""

from __future__ import annotations

import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
sys.stdout.reconfigure(encoding="utf-8")

from tr import counted, parse_skill, scan  # noqa: E402

SETLER = [
    ("İnsan — olağan kayıt", "insan", False),
    ("İnsan — resmî/ağır kayıt", "insan-zor", False),
    ("Yapay — klasik YZ Türkçesi", "yapay", True),
    ("Yapay — modern/kaçamak", "yapay-zor", True),
]


def oku(klasor: str) -> list[tuple[str, str]]:
    return [(f.name, f.read_text(encoding="utf-8")) for f in sorted((HERE / "korpus" / klasor).glob("*.txt"))]


def main() -> int:
    ayrinti = "--ayrinti" in sys.argv
    patterns = parse_skill()
    insan_say: list[int] = []
    yapay_say: list[int] = []

    print(f"{'set':28} {'n':>2} {'işaretlenen':>12} {'ort. bulgu':>11} {'ort./100 kelime':>16}")
    for ad, klasor, yapay in SETLER:
        dosyalar = oku(klasor)
        say, yuz = [], []
        for isim, metin in dosyalar:
            bulgu = counted(scan(metin, patterns))
            say.append(len(bulgu))
            yuz.append(len(bulgu) * 100 / len(metin.split()))
            if ayrinti:
                etiketler = [f"§{b['kalip']} {b['ifade']}" for b in bulgu]
                print(f"    {isim:28} {len(bulgu):3}  {etiketler}")
        (yapay_say if yapay else insan_say).extend(say)
        isaret = sum(1 for x in say if x > 0)
        print(f"{ad:28} {len(say):2} {isaret:>7}/{len(say):<4} "
              f"{statistics.mean(say):11.1f} {statistics.mean(yuz):16.1f}")

    print()
    print("Eşik analizi — 'sayılan bulgu >= k ise yapay de' kuralı:")
    print(f"{'k':>2} {'doğru tespit':>14} {'yanlış alarm':>14}")
    for k in range(1, 7):
        dogru = sum(1 for x in yapay_say if x >= k)
        yanlis = sum(1 for x in insan_say if x >= k)
        print(f"{k:2} {dogru:>9}/{len(yapay_say):<4} {yanlis:>9}/{len(insan_say):<4}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
