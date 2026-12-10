"""Check the Git index for common leaks and unreviewed artwork."""

import argparse
import hashlib
import re
import subprocess
import sys
import unicodedata
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = {".gitattributes", ".gitignore", "LICENSE", "README.md", "README.zh-CN.md"}
# Pin both path and content. Review the artwork and its metadata before changing a digest.
REVIEWED_PNGS = {
    "brand/cover.png": "2a3ab1aa07f03b0070f055a2eae63428ca50bd0fe6fc36ec25361a6d05f50c2d",
    "skills/survey2scene/assets/survey2scene.png":
        "c58686d878704accdc31f5d24679df48038af4fbcc2ceaf0ef8de38dcce9d407",
}
SUFFIXES = {
    "examples": {".csv", ".md"},
    "skills/survey2scene": {".md", ".py", ".yaml"},
    "tests": {".py"},
    "tools": {".py"},
}
RULES = {
    "personal path": r"(?i)(?:[a-z]:[\\/]users[\\/]|/(?:home|users)/)[^/\s\\]+",
    "email address": r"(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}",
    "credential": r"(?i)(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[\w-]{30,}|"
                  r"github_pat_[\w-]{30,}|sk-[\w-]{24,}|AKIA[A-Z0-9]{16})",
    "secret value": r"(?i)(?:api[_-]?key|access[_-]?token|password|signature)\s*[:=]\s*\S{6,}",
    "URL with credentials": r"(?i)https?://[^\s/]+@",
    "embedded file": r"(?i)data:[\w.+/-]+;base64,",
}


def normalize(text):
    return unicodedata.normalize("NFKC", unquote(text)).casefold()


def allowed_path(name):
    if name in ROOT_FILES:
        return True
    path = PurePosixPath(name)
    return not any(part.startswith(".") for part in path.parts) and any(
        name.startswith(folder + "/") and path.suffix in extensions
        for folder, extensions in SUFFIXES.items()
    )


def inspect_artwork(name, mode, data, terms):
    if mode != "100644" or hashlib.sha256(data).hexdigest() != REVIEWED_PNGS[name]:
        return ["unreviewed artwork"]
    # Only the exact verified files reach this point. Check their non-pixel
    # chunks against the private list without matching compressed image bytes.
    fields = [name]
    pos = 8
    while pos + 12 <= len(data):
        size = int.from_bytes(data[pos:pos + 4], "big")
        if data[pos + 4:pos + 8] != b"IDAT":
            fields.append(data[pos + 8:pos + 8 + size].decode("utf-8", "replace"))
        pos += size + 12
    text = normalize("\n".join(fields))
    return ["private term"] if any(term in text for term in terms) else []


def inspect_entry(name, mode, data, terms):
    if name in REVIEWED_PNGS:
        return inspect_artwork(name, mode, data, terms)
    issues = []
    if mode not in ("100644", "100755") or not allowed_path(name):
        issues.append("unexpected file type or location")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return issues + ["non-UTF-8 file"]
    if any(ord(c) < 32 and c not in "\r\n\t" for c in text):
        issues.append("binary or control characters")
    combined = name + "\n" + text
    normalized = normalize(combined)
    if any(term in normalized for term in terms):
        issues.append("private term")
    for label, pattern in RULES.items():
        if re.search(pattern, combined) or re.search(pattern, normalized):
            issues.append(label)
    return issues


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.PIPE)


def read_terms(source):
    if source is None:
        return []
    if source == "-":
        data = sys.stdin.buffer.read()
    else:
        path = Path(source).resolve()
        if ROOT == path or ROOT in path.parents:
            raise ValueError("Keep the exclusion list outside this repository")
        data = path.read_bytes()
    terms = [normalize(s.strip()) for s in data.decode("utf-8-sig").splitlines() if s.strip()]
    if not terms:
        raise ValueError("The supplied exclusion list is empty")
    return terms


def check(terms):
    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != ROOT:
        raise ValueError("Run this tool in a standalone Survey2Scene checkout")
    entries = git("ls-files", "--stage", "-z").split(b"\0")
    names = set()
    failures = 0
    for number, entry in enumerate(filter(None, entries), 1):
        header, raw_name = entry.split(b"\t", 1)
        mode, oid, stage = header.decode("ascii").split()
        if stage != "0":
            raise ValueError("Resolve index conflicts before checking")
        name = raw_name.decode("utf-8")
        names.add(name)
        data = git("cat-file", "blob", oid) if mode.startswith("100") else b""
        issues = inspect_entry(name, mode, data, terms)
        if issues:
            # Do not echo sensitive text, paths or private exclusion terms.
            print(f"Index entry {number}: {', '.join(issues)}")
            failures += 1
    required = ROOT_FILES | set(REVIEWED_PNGS) | {
        "skills/survey2scene/SKILL.md", "skills/survey2scene/agents/openai.yaml"
    }
    if required - names:
        raise ValueError("Required release files are missing from the index")
    print(f"Inspected {len(names)} indexed files. Flagged {failures}.")
    print("Review history, attribution and commit identity separately.")
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deny-file", help="External UTF-8 terms, one per line, or - for stdin")
    args = parser.parse_args()
    try:
        return check(read_terms(args.deny_file))
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        parser.error("Cannot read the Git index or UTF-8 input")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
