#!/usr/bin/env python3
"""Build the MkDocs site, verify it fits under 9.5 MB, and upload via FTP/FTPS."""

from __future__ import annotations

import ftplib
import os
import subprocess
import sys
from pathlib import Path

MAX_SITE_BYTES = int(9.5 * 1024 * 1024)
PROJECT_ROOT = Path(__file__).resolve().parent
SITE_DIR = PROJECT_ROOT / "site"
ENV_FILE = PROJECT_ROOT / ".env"


def load_dotenv(env_path: Path) -> None:
    """Load KEY=VALUE pairs from a local .env file without overriding existing env vars."""
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def build_site() -> None:
    """Run mkdocs build --clean in the project root."""
    project_root = Path(__file__).resolve().parent
    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--clean"],
        cwd=project_root,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"mkdocs build failed with exit code {result.returncode}")


def check_site_size(site_dir: Path) -> int:
    """Return total byte size of site_dir and fail if it exceeds MAX_SITE_BYTES."""
    if not site_dir.is_dir():
        raise FileNotFoundError(f"Build directory not found: {site_dir}")

    total_bytes = sum(p.stat().st_size for p in site_dir.rglob("*") if p.is_file())
    mb = total_bytes / (1024 * 1024)
    print(f"Built site size: {mb:.2f} MB ({total_bytes:,} bytes)")

    if total_bytes >= MAX_SITE_BYTES:
        raise RuntimeError(
            f"Site size {mb:.2f} MB exceeds the 9.50 MB safety limit for Register4Less."
        )
    return total_bytes


def ensure_remote_dir(ftp: ftplib.FTP, remote_dir: str) -> None:
    """Create nested remote directories if they do not exist and cwd into remote_dir."""
    parts = [part for part in remote_dir.strip("/").split("/") if part]
    if remote_dir.startswith("/"):
        ftp.cwd("/")
    for part in parts:
        try:
            ftp.cwd(part)
        except ftplib.error_perm:
            ftp.mkd(part)
            ftp.cwd(part)


def upload_directory(ftp: ftplib.FTP, local_dir: Path, remote_base: str) -> int:
    """Recursively upload local_dir contents to remote_base."""
    ensure_remote_dir(ftp, remote_base)
    uploaded = 0

    for root, _, files in os.walk(local_dir):
        rel = Path(root).relative_to(local_dir)
        target_dir = remote_base.rstrip("/") + (f"/{rel.as_posix()}" if str(rel) != "." else "")
        ensure_remote_dir(ftp, target_dir or "/")

        for filename in sorted(files):
            local_file = Path(root) / filename
            with local_file.open("rb") as fh:
                ftp.storbinary(f"STOR {filename}", fh)
            uploaded += 1

    return uploaded


def main() -> int:
    load_dotenv(ENV_FILE)
    required_vars = ("FTP_HOST", "FTP_USER", "FTP_PASS", "FTP_REMOTE_DIR")
    missing = [var for var in required_vars if not os.environ.get(var)]
    if missing:
        print(f"Missing required environment variables: {', '.join(missing)}", file=sys.stderr)
        return 1

    build_site()
    check_site_size(SITE_DIR)

    host = os.environ["FTP_HOST"]
    user = os.environ["FTP_USER"]
    password = os.environ["FTP_PASS"]
    remote_dir = os.environ["FTP_REMOTE_DIR"]
    use_tls = os.environ.get("FTP_USE_TLS", "true").lower() in ("1", "true", "yes")

    ftp_cls = ftplib.FTP_TLS if use_tls else ftplib.FTP
    print(f"Connecting to {host} ({'FTPS' if use_tls else 'FTP'})...")
    with ftp_cls(host, timeout=30) as ftp:
        ftp.login(user=user, passwd=password)
        if isinstance(ftp, ftplib.FTP_TLS):
            ftp.prot_p()
        count = upload_directory(ftp, SITE_DIR, remote_dir)

    print(f"Deployment complete: uploaded {count} files to {remote_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
