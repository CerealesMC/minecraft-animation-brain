"""Install the verified Reference Scout folder for Codex or Claude Code."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
NAME = "minecraft-reference-scout"
CLIENTS = {"codex": ".agents", "claude": ".claude"}


def sources():
    source = HERE / "skills" / NAME
    manifest = json.loads((HERE / "skill-files.json").read_text("utf8"))
    if not source.resolve().is_relative_to(HERE) or source.is_symlink():
        raise ValueError("Extract the kit before installing.")
    files = {}
    for key, digest in sorted(manifest.items()):
        path = source / key
        if (path.is_symlink() or not path.resolve().is_relative_to(source.resolve())
                or path.relative_to(source).as_posix() != key or ".." in path.parts
                or path.suffix not in {".md", ".yaml", ".py", ".json", ".jpg", ".png"}
                or any(component.startswith(".") for component in Path(key).parts)):
            raise ValueError("Unexpected path in the file list.")
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            # A Git client may check out text with Windows line endings.
            if path.suffix not in {".jpg", ".png"}:
                data = data.replace(b"\r\n", b"\n")
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError("Unexpected contents in " + key + ". Start with a clean copy.")
        files[key] = data
    if not {"SKILL.md", "scripts/scout.py", "assets/atlas.json", "assets/directions.json"} <= files.keys():
        raise ValueError("Incomplete file list.")
    return files


def install(files, home, client, dry):
    dest = home / CLIENTS[client] / "skills" / NAME
    if not dest.resolve().is_relative_to(home):
        raise ValueError("The installation directory points outside the chosen location.")
    if dest.exists() or dest.is_symlink():
        print("Skipped existing directory", dest)
        return
    members = {k: v for k, v in files.items() if client == "codex" or not k.startswith("agents/")}
    if dry:
        print("Would install", len(members), "files to", dest)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        fresh = Path(tmp) / NAME
        for rel, data in members.items():
            path = fresh / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        fresh.rename(dest)
    print("Installed", len(members), "files to", dest)


def export(files, folder, dry):
    target = folder.expanduser().resolve() / (NAME + ".zip")
    if target.exists() or target.is_symlink():
        raise FileExistsError(target)
    if dry:
        print("Would write", target)
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "x") as z:
        for rel, data in files.items():
            if not rel.startswith("agents/"):
                info = ZipInfo(NAME + "/" + rel, (2026, 12, 30, 12, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, data, ZIP_DEFLATED, compresslevel=8)
    print("Wrote", target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--target", choices=(*CLIENTS, "both"), default="codex")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--project", type=Path, help="Use an existing project directory instead of home.")
    mode.add_argument("--zip-dir", type=Path, help="Write a single portable skill ZIP instead of installing.")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    try:
        files = sources()
        if args.zip_dir:
            export(files, args.zip_dir, args.dry_run)
            return
        home = (args.project or Path.home()).expanduser().resolve()
        if not home.is_dir():
            p.error("Choose an existing project folder.")
        for client in CLIENTS if args.target == "both" else [args.target]:
            install(files, home, client, args.dry_run)
    except (ValueError, TypeError, OSError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
