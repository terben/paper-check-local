"""Build the four test cases from the public arXiv sources.

The papers are not redistributed (arXiv default licence). This module downloads the pinned arXiv versions,
plants the test errors (data/plants.json, same replacements as used for the published results) into papers
A-C, leaves paper D unchanged as a control, and prepares all four with papercheck.prepare.

IMPORTANT: the answer key (testcases/answer_key.md) describes every planted error. If you test a model or
agent with these cases, make sure it cannot read the key or this repository (e.g. run it in a directory
outside the repository and without internet access).
"""
from __future__ import annotations

import gzip
import io
import json
import shutil
import tarfile
import urllib.request
from pathlib import Path

from .prepare import prepare

# test case -> (arXiv id with pinned version, main file stem, LaTeX engine)
PAPERS = {
    "paper_A": ("1204.4293v1", "ms", "latex"),
    "paper_B": ("1504.03187v3", "CompSim", "pdflatex"),
    "paper_C": ("1109.1743v1", "17498", "pdflatex"),
    "paper_D": ("0902.0619v1", "ms", "latex"),
}
PLANTS = Path(__file__).resolve().parent / "data" / "plants.json"
# Small source fixes, applied before planting, so that the result matches the files used for the published runs:
#   paper_A: three MacRoman bytes in the arXiv source (quotes around "optimal", the o in Gorski);
#   paper_B: the arXiv source lacks the MNRAS class files; they are taken from paper_A's source.
BYTE_FIXES = {"paper_A": [(b"\xd4", "\u00d4".encode()), (b"\xd5", "\u00d5".encode()), (b"\x97", b"{\\'o}")]}
BORROW = {"paper_B": ("paper_A", ["mn2e.cls", "mn2e.bst"])}


def download(arxiv_id: str, cache: Path) -> bytes:
    f = cache / f"{arxiv_id}.src"
    if not f.exists():
        cache.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(f"https://arxiv.org/e-print/{arxiv_id}",
                                     headers={"User-Agent": "paper-check-local testcases"})
        with urllib.request.urlopen(req, timeout=120) as r:
            f.write_bytes(r.read())
    return f.read_bytes()


def extract(data: bytes, dest: Path, stem: str):
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    raw = gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data
    try:
        with tarfile.open(fileobj=io.BytesIO(raw)) as t:
            t.extractall(dest, filter="data")
    except tarfile.ReadError:  # single-file submission
        (dest / f"{stem}.tex").write_bytes(raw)


def plant(src: Path, arxiv_id: str):
    base = arxiv_id.split("v")[0]
    reps = [p for p in json.loads(PLANTS.read_text(encoding="utf-8"))["replacements"] if p["arxiv"] == base]
    by_file = {}
    for p in reps:
        by_file.setdefault(p["file"], []).append(p)
    for fname, ps in by_file.items():
        path = src / fname
        orig = path.read_text(encoding="utf-8", errors="surrogateescape")
        text = orig
        for p in ps:
            n = orig.count(p["old"])
            if n != 1:
                raise SystemExit(f"{p['id']}: text to replace found {n} times in {arxiv_id}/{fname}; "
                                 f"has the arXiv source changed?")
            text = text.replace(p["old"], p["new"])
        path.write_text(text, encoding="utf-8", errors="surrogateescape")
    return len(reps)


def build(dest: Path, papers=None, verify: bool = False):
    dest = Path(dest)
    cache = dest / "cache"
    for name in papers or PAPERS:
        arxiv_id, stem, engine = PAPERS[name]
        src = dest / "build" / name
        extract(download(arxiv_id, cache), src, stem)
        for f in (src / f"{stem}.tex", src / f"{stem}.bbl"):
            for old, new in BYTE_FIXES.get(name, []):
                if f.exists():
                    f.write_bytes(f.read_bytes().replace(old, new))
        if name in BORROW:
            other, files = BORROW[name]
            o_id, o_stem, _ = PAPERS[other]
            o_src = dest / "build" / f"_{other}_src"
            extract(download(o_id, cache), o_src, o_stem)
            for f in files:
                if not (src / f).exists():
                    shutil.copy(o_src / f, src / f)
        n = plant(src, arxiv_id)
        out = dest / name / f"{name}.tex"
        info = prepare(src / f"{stem}.tex", out, engine=engine, verify=verify)
        print(f"{name}: arXiv {arxiv_id}, {n} planted replacements, -> {out} {info}")
