"""SKILL.md ayrıştırma ve Türkçe metin yardımcıları. Dış bağımlılık yok."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT / "SKILL.md"

_TR_LOWER = str.maketrans("IİĞÜŞÖÇ", "ıiğüşöç")


def lower(text: str) -> str:
    """Türkçe'ye uygun küçük harf: I→ı, İ→i (str.lower bunu yanlış yapar)."""
    return text.translate(_TR_LOWER).lower()


@dataclass
class Pattern:
    number: int
    title: str
    phrases: list[str] = field(default_factory=list)
    before: list[str] = field(default_factory=list)
    after: list[str] = field(default_factory=list)
    weak_alone: bool = False


def _quote_block(lines: list[str], start: int) -> tuple[str, int]:
    """`start` satırından itibaren `> ` ile başlayan satırları birleştirir."""
    parts = []
    i = start
    while i < len(lines) and lines[i].startswith(">"):
        parts.append(lines[i].lstrip("> ").rstrip())
        i += 1
    return "\n".join(parts), i


def parse_skill(path: Path = SKILL_PATH) -> list[Pattern]:
    lines = path.read_text(encoding="utf-8").splitlines()
    patterns: list[Pattern] = []
    current: Pattern | None = None
    i = 0
    while i < len(lines):
        line = lines[i]
        heading = re.match(r"^### ([0-9]+)\. (.+)$", line)
        if heading:
            current = Pattern(int(heading.group(1)), heading.group(2).strip())
            patterns.append(current)
            i += 1
            continue
        if line.startswith("## "):
            current = None
        if current is None:
            i += 1
            continue
        if line.startswith("**Belirti:**"):
            body = line[len("**Belirti:**"):].strip()
            current.phrases = [p.strip() for p in body.split(";") if p.strip()]
        elif "*tek başına zayıf*" in line:
            current.weak_alone = True
        if line.startswith("**Önce"):
            text, i = _quote_block(lines, i + 1)
            current.before.append(text)
            continue
        if line.startswith("**Sonra"):
            text, i = _quote_block(lines, i + 1)
            current.after.append(text)
            continue
        i += 1
    return patterns


def find_phrases(text: str, phrases: list[str]) -> list[str]:
    """Metinde geçen belirti ifadelerini döndürür (Türkçe küçük harfle, kelime sınırlı)."""
    low = lower(text)
    hits = []
    for phrase in phrases:
        p = lower(phrase)
        # "… X" biçimindeki şablon ifadelerde üç noktayı joker say
        parts = [re.escape(s.strip()) for s in p.split("…") if s.strip()]
        if not parts:
            continue
        core = r".{0,40}?".join(parts)
        # "-mektedir" gibi ek kalıpları ve ", ve" gibi noktalama kalıpları kelime içinde
        # aranır; harfle başlayanlar kelime başında. Türkçe ekler sağ sınırı bozduğu için
        # sağda harf devamına her zaman izin verilir.
        if p.startswith("-"):
            core = r".{0,40}?".join(re.escape(s.strip()) for s in p[1:].split("…") if s.strip())
            regex = core
        elif p[0].isalpha():
            regex = rf"(?<![^\W\d_]){core}"
        else:
            regex = core
        if re.search(regex, low):
            hits.append(phrase)
    return hits
