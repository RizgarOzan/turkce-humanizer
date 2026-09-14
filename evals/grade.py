#!/usr/bin/env python3
"""Deneme koşularını evals.json'daki makine denetimleriyle puanlar.

Kullanım:
    python evals/grade.py <iterasyon-klasörü>

Klasör yapısı (skill-creator ile aynı):
    <iterasyon>/eval-<ad>/<with_skill|without_skill>/run-1/outputs/son.md

Her koşu klasörüne grading.json yazar. Aynı klasörde llm_grading.json varsa
(model puanlayıcının çıktısı: [{text, passed, evidence}]) onu da birleştirir.
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.stdout.reconfigure(encoding="utf-8")

from tr import counted, lower, scan, strip_code  # noqa: E402

FENCE = re.compile(r"```.*?```", re.DOTALL)


def findings(text: str) -> list[str]:
    return [f"§{f['kalip']}:{f['ifade']}" for f in counted(scan(text))]


def dash_count(text: str) -> int:
    n = 0
    for line in strip_code(text).splitlines():
        body = line.lstrip()
        if body[:2] in ("— ", "– "):  # konuşma çizgisi
            body = body[2:]
        n += body.count("—") + body.count("–")
    return n


def check(ev: dict, src: str, out: str) -> list[dict]:
    c = ev.get("checks", {})
    res = []

    def add(text, passed, evidence):
        res.append({"text": text, "passed": bool(passed), "evidence": evidence})

    if "max_findings" in c:
        f = findings(out)
        add(f"[makine] tara.py bulgusu ≤ {c['max_findings']}", len(f) <= c["max_findings"], f"{len(f)} bulgu: {f[:8]}")
    if c.get("no_dash"):
        d = dash_count(out)
        add("[makine] düzyazıda uzun/kısa tire yok (diyalog çizgisi hariç)", d == 0, f"{d} tire")
    if "min_len_ratio" in c:
        r = len(out.split()) / max(1, len(src.split()))
        add(f"[makine] uzunluk kaynağın ≥ %{int(c['min_len_ratio']*100)}'i", r >= c["min_len_ratio"], f"oran {r:.2f}")
    if "min_words" in c:
        add(f"[makine] en az {c['min_words']} kelime", len(out.split()) >= c["min_words"], f"{len(out.split())} kelime")
    for pat in c.get("must_contain", []):
        m = re.search(pat, out) or re.search(lower(pat), lower(out))
        add(f"[makine] içeriyor: {pat}", m, "bulundu" if m else "YOK")
    for pat in c.get("must_not_contain", []):
        m = re.search(re.escape(lower(pat)), lower(out))
        add(f"[makine] içermiyor: {pat}", not m, "yok" if not m else f"VAR: {m.group(0)}")
    if c.get("code_blocks_identical"):
        a, b = FENCE.findall(src), FENCE.findall(out)
        add("[makine] kod blokları birebir aynı", a == b, f"kaynak {len(a)}, çıktı {len(b)} blok; eşit={a == b}")
    if "min_similarity" in c:
        s = difflib.SequenceMatcher(None, src.strip(), out.strip()).ratio()
        add(f"[makine] kaynağa benzerlik ≥ {c['min_similarity']}", s >= c["min_similarity"], f"benzerlik {s:.3f}")
    if "min_headings" in c:
        h = len(re.findall(r"(?m)^#{1,6} ", out))
        add(f"[makine] en az {c['min_headings']} başlık", h >= c["min_headings"], f"{h} başlık")
    if c.get("min_dashes"):
        d = dash_count(out)
        add(f"[makine] en az {c['min_dashes']} tire (ses örneği tireli)", d >= c["min_dashes"], f"{d} tire")
    return res


def main() -> int:
    it = Path(sys.argv[1])
    evals = {e["name"]: e for e in json.loads((HERE / "evals.json").read_text(encoding="utf-8"))["evals"]}
    rows = []
    for eval_dir in sorted(it.glob("eval-*")):
        name = eval_dir.name[len("eval-"):]
        ev = evals.get(name)
        if not ev:
            continue
        src = (HERE / ev["file"]).read_text(encoding="utf-8")
        for run_dir in sorted(eval_dir.glob("*/run-*")):
            out_file = run_dir / "outputs" / "son.md"
            if not out_file.exists():
                print(f"eksik: {out_file}")
                continue
            out = out_file.read_text(encoding="utf-8")
            exps = check(ev, src, out)
            llm = run_dir / "llm_grading.json"
            if llm.exists():
                exps += json.loads(llm.read_text(encoding="utf-8"))
            passed = sum(e["passed"] for e in exps)
            grading = {
                "expectations": exps,
                "summary": {"passed": passed, "failed": len(exps) - passed, "total": len(exps),
                            "pass_rate": round(passed / len(exps), 3) if exps else 0},
            }
            (run_dir / "grading.json").write_text(json.dumps(grading, ensure_ascii=False, indent=2), encoding="utf-8")
            cfg = run_dir.parent.name
            rows.append((name, cfg, passed, len(exps), [e["text"] for e in exps if not e["passed"]]))
    for name, cfg, p, t, fails in rows:
        print(f"{name:<22} {cfg:<14} {p}/{t}  " + ("; ".join(fails) if fails else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
