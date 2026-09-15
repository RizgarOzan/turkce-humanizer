"""SKILL.md ayrıştırma ve Türkçe metin yardımcıları. Dış bağımlılık yok."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT / "SKILL.md"

_TR_LOWER = str.maketrans("IİĞÜŞÖÇ", "ıiğüşöç")
JOKER = r"\S*\s+(?:[^\s.!?;:]+\s+){0,4}?"


def lower(text: str) -> str:
    """Türkçe'ye uygun küçük harf: I→ı, İ→i (str.lower bunu yanlış yapar)."""
    return text.translate(_TR_LOWER).lower()


@dataclass
class Pattern:
    number: int
    title: str
    phrases: list[str] = field(default_factory=list)
    weak_phrases: list[str] = field(default_factory=list)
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
        elif line.startswith("**Zayıf belirti:**"):
            body = line[len("**Zayıf belirti:**"):].strip()
            current.weak_phrases = [p.strip() for p in body.split(";") if p.strip()]
            current.phrases += current.weak_phrases
        elif "tek başına zayıf" in lower(line):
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
        # "^" ile başlayan ifade yalnızca cümle başında aranır (satır başı ya da
        # bir önceki cümlenin noktalamasından sonra); cümle içindeki "ayrıca" olağandır
        anchored = p.startswith("^")
        if anchored:
            p = p[1:]
        body = p[1:] if p.startswith("-") else p
        # "…" joker: aynı cümle içinde en fazla dört sözcük (ekli sözcük tek sayılır)
        parts = [re.escape(s.strip()) for s in body.split("…") if s.strip()]
        if not parts:
            continue
        core = JOKER.join(parts)
        # "-mektedir" gibi ek kalıpları ve ", ve" gibi noktalama kalıpları kelime içinde
        # aranır; harfle başlayanlar kelime başında. Türkçe ekler sağ sınırı bozduğu için
        # sağda harf devamına her zaman izin verilir.
        if anchored:
            regex = r"(?m)(?:^[\s>*_#+-]*|(?<=[.!?:] ))" + core
        elif p.startswith("-"):
            regex = core
        elif p[0].isalpha():
            regex = rf"(?<![^\W\d_]){core}"
        else:
            # ", ve" gibi noktalama kalıpları: sonraki harf yeni bir sözcüğün devamı olmasın
            # (", veri" eşleşmesin)
            regex = core + (r"(?![^\W\d_])" if body[-1].isalpha() else "")
        if re.search(regex, low):
            hits.append(phrase)
    return hits


def strip_code(text: str) -> str:
    """Kod bloklarını ve satır içi kodu siler; satır sayısı korunur."""
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", text)


def scan(text: str, patterns: list[Pattern] | None = None) -> list[dict]:
    """Düzyazıdaki belirti ifadelerini satır satır bulur."""
    patterns = [p for p in (patterns or parse_skill()) if p.phrases]
    out = []
    for lineno, line in enumerate(strip_code(text).splitlines(), start=1):
        for p in patterns:
            for phrase in find_phrases(line, p.phrases):
                out.append({"satir": lineno, "kalip": p.number, "baslik": p.title,
                            "ifade": phrase.lstrip("^"),
                            "zayif": p.weak_alone or phrase in p.weak_phrases})
    return out


def counted(findings: list[dict]) -> list[dict]:
    """Sayılan bulgular (§ 'Ne zaman dokunulmaz': güvence, belirtilerin bir aradalığıdır).

    Güçlü belirtiler her zaman sayılır. Zayıf belirtiler tek başına Türkçenin resmî
    kaydında olağandır (mevzuat, tez, denetim raporu bunları bir insan yazdığında da
    kullanır), bu yüzden ancak şu iki durumda sayılır: yanlarında en az bir güçlü
    belirti varsa, ya da üç ayrı kalıptan gelen en az altı zayıf belirti varsa.
    """
    weak = [f for f in findings if f["zayif"]]
    strong = [f for f in findings if not f["zayif"]]
    yigin = len(weak) >= 6 and len({f["kalip"] for f in weak}) >= 3
    return strong + (weak if strong or yigin else [])


def dash_lines(text: str) -> list[int]:
    """Uzun/kısa tire içeren satırlar. Satır başındaki konuşma çizgisi (TDK) sayılmaz."""
    out = []
    for n, line in enumerate(text.splitlines(), start=1):
        body = line.lstrip()
        if body[:2] in ("— ", "– "):
            body = body[2:]
        if "—" in body or "–" in body:
            out.append(n)
    return out
