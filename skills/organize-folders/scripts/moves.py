#!/usr/bin/env python3
"""Move files by an agreed list, keep a log, and put them back.

  moves.py copy  FOLDER NEW_FOLDER   copy the whole folder, never onto an existing one
  moves.py check FOLDER LIST.json    say what is wrong with the list; moves nothing
  moves.py apply FOLDER LIST.json    check, then move, writing FOLDER/_moves/<date>.csv
  moves.py undo  FOLDER LOG.csv      put every file back

LIST.json is {"moves": [{"from": "a.txt", "to": "sales/a.txt"}]}, paths from FOLDER.
It never deletes a file, never writes over one, and never touches one outside FOLDER.
"""
import csv
import hashlib
import json
import os
import shutil
import sys
import time

LOG_DIR = "_moves"
CODE = {".git", "node_modules", ".claude"}


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def inside(root, rel):
    """The full path of rel, or None when it leaves the folder or passes through a shortcut."""
    if not isinstance(rel, str) or not rel.strip() or os.path.isabs(rel) or "\0" in rel:
        return None
    parts = rel.replace("\\", "/").split("/") if os.name == "nt" else rel.split("/")
    if any(p in ("", ".", "..") for p in parts):
        return None
    here = root
    for p in parts[:-1]:
        here = os.path.join(here, p)
        if os.path.islink(here):
            return None
    return os.path.join(root, *parts)


def same_file(a, b):
    try:
        return os.path.samefile(a, b)
    except OSError:
        return False


def problems(root, moves):
    out, froms, tos = [], set(), {}
    for n, m in enumerate(moves, 1):
        src, dst = m.get("from"), m.get("to")
        a, b = inside(root, src), inside(root, dst)
        if not a or not b:
            out.append(f"{n}. a path is empty, leaves the folder or goes through a shortcut: {src} -> {dst}")
            continue
        parts = set(src.split("/")) | set(dst.split("/"))
        if parts & CODE or src.split("/")[0] == LOG_DIR or dst.split("/")[0] == LOG_DIR:
            out.append(f"{n}. this place is not to be touched: {src} -> {dst}")
            continue
        if os.path.islink(a) or not os.path.isfile(a):
            out.append(f"{n}. not a file here (list files one by one, not folders): {src}")
            continue
        if src in froms:
            out.append(f"{n}. the same file is in the list twice: {src}")
        froms.add(src)
        key = os.path.normpath(b).casefold()
        if key in tos:
            out.append(f"{n}. two files would get one name: {tos[key]} and {src} -> {dst}")
        tos[key] = src
        if os.path.lexists(b) and not (same_file(a, b) and src != dst):
            out.append(f"{n}. there is already a file at the new place: {dst}")
        up = os.path.dirname(b)
        while len(up) > len(root):
            if os.path.lexists(up) and not os.path.isdir(up):
                out.append(f"{n}. a file has the name of the new folder: {os.path.relpath(up, root)}")
            up = os.path.dirname(up)
        if os.path.splitext(src)[1].lower() != os.path.splitext(dst)[1].lower():
            out.append(f"{n}. the ending of the name changed: {src} -> {dst}")
    return out


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
    moves = data["moves"] if isinstance(data, dict) else data
    if not isinstance(moves, list) or not all(isinstance(m, dict) for m in moves):
        sys.exit("The list is not in the right form.")
    return [m for m in moves if m.get("from") != m.get("to")]


def move(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True)
    if os.path.lexists(b) and not same_file(a, b):
        raise FileExistsError(b)
    os.rename(a, b)


def new_log(root):
    folder = os.path.join(root, LOG_DIR)
    os.makedirs(folder, exist_ok=True)
    stamp, n = time.strftime("%Y-%m-%d-%H%M%S"), 1
    path = os.path.join(folder, f"{stamp}.csv")
    while os.path.exists(path):
        n += 1
        path = os.path.join(folder, f"{stamp}-{n}.csv")
    return path


def apply(root, moves):
    bad = problems(root, moves)
    if bad:
        print("\n".join(bad))
        sys.exit("Nothing was moved.")
    if not moves:
        sys.exit("The list is empty. Nothing was moved.")
    log = new_log(root)
    # utf-8-sig: Excel then shows Arabic names correctly.
    with open(log, "x", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["from", "to", "sha256"])
        for done, m in enumerate(moves):
            a, b = inside(root, m["from"]), inside(root, m["to"])
            try:
                before = digest(a)
                # The row is written first, so a stop in the middle can still be undone.
                w.writerow([m["from"], m["to"], before])
                f.flush()
                os.fsync(f.fileno())
                move(a, b)
                if digest(b) != before:
                    raise OSError("the file changed while it moved")
            except OSError as e:
                sys.exit(f"Stopped at {m['from']}: {e}. {done} moved before it. The list so far: {log}")
    print(f"Moved {len(moves)} files. List: {os.path.relpath(log, root)}")


def undo(root, log):
    with open(log, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    back, already, failed = 0, 0, []
    for r in reversed(rows):
        a, b = inside(root, r["from"]), inside(root, r["to"])
        if not a or not b:
            failed.append(f"{r['to']}: the path is not safe")
        elif os.path.isfile(b) and (not os.path.lexists(a) or same_file(a, b)):
            changed = digest(b) != r["sha256"]
            try:
                move(b, a)
                back += 1
                if changed:
                    print(f"Put back, but someone edited it after the move: {r['from']}")
            except OSError as e:
                failed.append(f"{r['to']}: {e}")
        elif os.path.isfile(a) and not os.path.lexists(b):
            already += 1
        elif os.path.lexists(a):
            failed.append(f"{r['to']}: another file is now at {r['from']}")
        else:
            failed.append(f"{r['to']}: the file is not there any more")
    print(f"Put back {back} of {len(rows)} files." + (f" {already} were already in place." if already else ""))
    if failed:
        print("Not put back:\n" + "\n".join(failed))
        sys.exit(1)


def main(argv):
    if len(argv) != 4 or argv[1] not in ("copy", "check", "apply", "undo"):
        sys.exit(__doc__)
    cmd, root, other = argv[1], os.path.realpath(argv[2]), argv[3]
    if not os.path.isdir(root):
        sys.exit(f"No such folder: {argv[2]}")
    if cmd == "copy":
        new = os.path.realpath(other)
        if os.path.lexists(new):
            sys.exit(f"There is already something at {other}. Nothing was copied.")
        if new.startswith(root + os.sep):
            sys.exit("The copy cannot be inside the folder itself.")
        shutil.copytree(root, new, symlinks=True)
        print(f"Copied to {new}")
    elif cmd == "check":
        moves = load(other)
        bad = problems(root, moves)
        print("\n".join(bad) if bad else f"The list is fine: {len(moves)} moves. Nothing was moved.")
        sys.exit(1 if bad else 0)
    elif cmd == "apply":
        apply(root, load(other))
    else:
        undo(root, other)


if __name__ == "__main__":
    main(sys.argv)
