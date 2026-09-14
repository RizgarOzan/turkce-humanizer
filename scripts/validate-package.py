#!/usr/bin/env python3
"""Türkçe Humanizer paket dosyalarını dış bağımlılık olmadan denetler."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent


def read_package_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise SystemExit(f"{path.relative_to(ROOT)} okunamadı: {error}")


SKILL_PATH = ROOT / "SKILL.md"
SKILL = read_package_file(SKILL_PATH)
README = read_package_file(ROOT / "README.md")
try:
    PLUGIN = json.loads(read_package_file(ROOT / ".claude-plugin" / "plugin.json"))
    MARKETPLACE = json.loads(read_package_file(ROOT / ".claude-plugin" / "marketplace.json"))
except json.JSONDecodeError as error:
    raise SystemExit(f".claude-plugin altındaki JSON bozuk: {error}")


def require_match(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


yaml_metadata = require_match(
    re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL),
    "SKILL.md YAML üstbilgiyle başlamalı",
).group(1)

for unsupported_field in ("version:", "compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(unsupported_field)}", yaml_metadata):
        raise SystemExit(f"Desteklenmeyen YAML alanını kaldır: {unsupported_field[:-1]}")

if not re.search(r"(?m)^name:\s*turkce-humanizer\s*$", yaml_metadata):
    raise SystemExit("SKILL.md üstbilgisinde name: turkce-humanizer olmalı")

skill_version = require_match(
    re.search(r'(?m)^\s+version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?\s*$', yaml_metadata),
    "SKILL.md'ye üç parçalı metadata.version ekle",
).group(1)
readme_version = require_match(
    re.search(r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", README),
    "README.md'ye sürüm kaydı ekle",
).group(1)

package_versions = {skill_version, readme_version, str(PLUGIN.get("version", ""))}
if len(package_versions) != 1:
    raise SystemExit(f"Bütün dosyalarda tek sürüm kullan: {sorted(package_versions)}")

skill_files = {path.relative_to(ROOT) for path in ROOT.rglob("SKILL.md")}
if SKILL_PATH.is_symlink() or skill_files != {Path("SKILL.md")}:
    raise SystemExit("Repo kökünde tek bir SKILL.md tut")
if PLUGIN.get("skills") != ["./"]:
    raise SystemExit("plugin.json içindeki skills alanı ['./'] olmalı")
if PLUGIN.get("name") != "turkce-humanizer" or MARKETPLACE.get("name") != "turkce-humanizer":
    raise SystemExit("plugin.json ve marketplace.json adı turkce-humanizer olmalı")
if [p.get("name") for p in MARKETPLACE.get("plugins", [])] != ["turkce-humanizer"]:
    raise SystemExit("marketplace.json tek bir turkce-humanizer eklentisi listelemeli")

pattern_numbers = [int(number) for number in re.findall(r"(?m)^### ([0-9]+)\. ", SKILL)]
pattern_count = len(pattern_numbers)
if pattern_count == 0 or pattern_numbers != list(range(1, pattern_count + 1)):
    raise SystemExit(f"SKILL.md kalıplarını 1'den başlayıp boşluksuz numarala: {pattern_numbers}")

readme_numbers = [int(number) for number in re.findall(r"(?m)^\| ([0-9]+) \|", README)]
if sorted(readme_numbers) != pattern_numbers:
    raise SystemExit(
        f"README tablolarında 1'den {pattern_count}'e her kalıp bir kez geçmeli: {sorted(readme_numbers)}"
    )
if f"## {pattern_count} kalıp" not in README:
    raise SystemExit(f"README kalıp bölümünün başlığı '{pattern_count} kalıp' olmalı")

skill_refs = {int(n) for n in re.findall(r"§([0-9]+)", SKILL)}
bad_refs = sorted(skill_refs - set(pattern_numbers))
if bad_refs:
    raise SystemExit(f"SKILL.md var olmayan kalıba §atıf yapıyor: {bad_refs}")

if len(SKILL.splitlines()) > 400:
    raise SystemExit("SKILL.md 400 satırı geçmemeli")

print(f"Türkçe Humanizer paketi v{skill_version} geçerli ({pattern_count} kalıp)")
