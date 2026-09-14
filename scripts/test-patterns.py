#!/usr/bin/env python3
"""SKILL.md içindeki her kalıbın örneklerini denetler.

Her kalıp için:
- "Belirti" satırı varsa, en az bir "Önce" örneği o belirtilerden birini içermeli
  (kalıp gerçekten gösterdiği şeyi göstersin).
- Hiçbir "Sonra" örneği kendi kalıbının belirtisini içermemeli.
- Hiçbir "Sonra" örneği uzun/kısa tire (— –) içermemeli (§ tire kuralı).
- Her kalıbın en az bir Önce ve bir Sonra örneği olmalı.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")

from tr import find_phrases, parse_skill  # noqa: E402

DASHES = ("—", "–", " -- ")


def main() -> int:
    patterns = parse_skill()
    errors: list[str] = []
    for p in patterns:
        tag = f"§{p.number} ({p.title})"
        if not p.before or not p.after:
            errors.append(f"{tag}: en az bir Önce ve bir Sonra örneği gerekli")
            continue
        if len(p.before) != len(p.after):
            errors.append(f"{tag}: Önce ({len(p.before)}) ve Sonra ({len(p.after)}) sayıları eşit olmalı")
        if p.phrases:
            if not any(find_phrases(b, p.phrases) for b in p.before):
                errors.append(f"{tag}: hiçbir Önce örneği Belirti listesindeki bir ifadeyi içermiyor")
            for a in p.after:
                hits = find_phrases(a, p.phrases)
                if hits:
                    errors.append(f"{tag}: Sonra örneği belirtiyi hâlâ içeriyor: {hits}")
        for a in p.after:
            if any(d in a for d in DASHES) and "(Paragrafı" not in a:
                errors.append(f"{tag}: Sonra örneğinde tire var")
    for e in errors:
        print("HATA:", e)
    print(f"{len(patterns)} kalıp denetlendi, {len(errors)} hata")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
