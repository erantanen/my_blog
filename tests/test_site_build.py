import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


class SiteBuildTests(unittest.TestCase):
    def test_build_preserves_legacy_urls_and_renders_markdown_wiki_notes(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary_path = Path(temporary_directory)
            content_path = temporary_path / "content"
            output_path = temporary_path / "output"

            legacy_article = content_path / "raylib" / "raylib_01.rst"
            legacy_article.parent.mkdir(parents=True)
            shutil.copy2(
                REPO_ROOT / "content" / "raylib" / "raylib_01.rst",
                legacy_article,
            )

            extra_path = content_path / "extra"
            extra_path.mkdir()
            shutil.copy2(
                REPO_ROOT / "content" / "extra" / "llms.txt",
                extra_path / "llms.txt",
            )

            wiki_note = content_path / "wiki" / "test-note.md"
            wiki_note.parent.mkdir()
            wiki_note.write_text(
                """Title: Markdown wiki test
Date: 2020-01-01 12:00
Author: Ed Rantanen
Category: wiki
Slug: markdown-wiki-test
Status: published

A wiki link: [[raylib_01]].

```python
print("markdown")
```
""",
                encoding="utf-8",
            )

            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pelican",
                    str(content_path),
                    "-o",
                    str(output_path),
                    "-s",
                    str(REPO_ROOT / "pelicanconf.py"),
                ],
                cwd=REPO_ROOT,
                check=True,
                capture_output=True,
                text=True,
            )

            self.assertTrue((output_path / "raylib_01.html").is_file())
            self.assertTrue((output_path / "llms.txt").is_file())

            rendered_note = (output_path / "markdown-wiki-test.html").read_text(
                encoding="utf-8"
            )
            self.assertIn('href="/raylib_01.html"', rendered_note)
            self.assertIn('class="codehilite"', rendered_note)


if __name__ == "__main__":
    unittest.main()
