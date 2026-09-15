#!/usr/bin/env python3
"""Bir metinde SKILL.md'deki belirti ifadelerini arar. Model gerektirmez.

Kullanım:
    python scripts/tara.py metin.md
    python scripts/tara.py metin.md --json
    type metin.md | python scripts/tara.py -

Yalnızca kelime listesi olan kalıpları yakalar; yapısal kalıpları (üçleme,
tek satırlık kapanış, kalın etiket) modelin kendisi bulur. Çıkan sonuç bir
kanıt değil, bakılacak yerlerin listesidir.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")

from tr import counted, dash_lines, scan, strip_code  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dosya", help="metin dosyası, ya da stdin için -")
    ap.add_argument("--json", action="store_true", help="makine okunur çıktı")
    args = ap.parse_args()

    text = sys.stdin.read() if args.dosya == "-" else Path(args.dosya).read_text(encoding="utf-8")
    findings = scan(text)
    dashes = dash_lines(strip_code(text))
    n_counted = len(counted(findings))

    if args.json:
        print(json.dumps({"bulgular": findings, "sayilan": n_counted, "tireli_satirlar": dashes},
                         ensure_ascii=False, indent=2))
        return 0

    if not findings and not dashes:
        print("Belirti listesinden hiçbir ifade bulunamadı.")
        return 0
    for f in findings:
        weak = " (tek başına zayıf)" if f["zayif"] else ""
        print(f"satır {f['satir']:>4}  §{f['kalip']:<2} {f['baslik']}: \"{f['ifade']}\"{weak}")
    if dashes:
        print(f"uzun/kısa tire içeren satırlar (konuşma çizgisi hariç): {', '.join(map(str, dashes))}")
    counts = Counter(f["kalip"] for f in findings)
    print()
    print("özet:", ", ".join(f"§{k}×{v}" for k, v in sorted(counts.items())) or "yok")
    print(f"sayılan bulgu: {n_counted} (zayıf belirtiler ancak yanlarında güçlü bir belirti\n               varsa ya da üç ayrı kalıptan altı taneyse sayılır)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
