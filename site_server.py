import os
from pathlib import Path

from starlette.staticfiles import StaticFiles
import uvicorn

PROJECT_ROOT = Path(__file__).resolve().parent


def create_app(site_directory=None):
    if site_directory is None:
        site_directory = os.environ.get(
            "MKDOCS_SITE_DIR", str(PROJECT_ROOT / "site")
        )

    return StaticFiles(
        directory=str(Path(site_directory).resolve()),
        html=True,
        check_dir=False,
    )


app = create_app()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
