"""Validate editor-controlled files before building the public artifact."""
from pathlib import Path
from urllib.parse import urlsplit
import re
import sys

from PIL import Image
import yaml


MEDIA = Path("assets/media")
FORMATS = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}


def validate_upload(path):
    if path.suffix.lower() not in FORMATS or path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("gunakan JPG, PNG, atau WebP maksimal 2 MB")
    with Image.open(path) as image:
        if image.format != FORMATS[path.suffix.lower()]:
            raise ValueError("isi gambar tidak cocok dengan ekstensi")
        if image.width * image.height > 24_000_000 or getattr(image, "is_animated", False):
            raise ValueError("gunakan gambar diam, maksimal 24 megapiksel")
        image.verify()
    with Image.open(path) as image:
        image.load()


def read_markdown(path, allowed):
    text = path.read_text(encoding="utf-8-sig")
    matter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.DOTALL)
    if not matter:
        raise ValueError("metadata YAML tidak ditemukan")
    fields = yaml.safe_load(matter[1])
    if not isinstance(fields, dict) or fields.keys() - allowed:
        raise ValueError("metadata di luar formulir CMS")
    if "{{<" in text or "{{%" in text:
        raise ValueError("gunakan Markdown biasa tanpa shortcode Hugo")
    return fields, text[matter.end():].strip()


def validate_article(path):
    fields, body = read_markdown(path, {"title", "description", "date", "penulis", "sampul", "alt_sampul", "topik", "dokumentasi", "draft"})
    url = fields.get("dokumentasi")
    if url is not None and url != "":
        validate_https_url(url, "tautan dokumentasi")
    if type(fields.get("draft")) is not bool:
        raise ValueError("status draf harus dipilih secara eksplisit")
    if not fields["draft"]:
        for name in ("title", "description", "date", "penulis", "topik"):
            if not fields.get(name):
                raise ValueError(f"kolom {name} harus diisi sebelum terbit")
        if not body:
            raise ValueError("isi kabar masih kosong")


def validate_about(path):
    links = ("instagram", "facebook", "youtube", "tautan_lain")
    fields, body = read_markdown(path, {"title", "description", "sampul", "alt_sampul", *links})
    if not fields.get("title") or not fields.get("description") or not body:
        raise ValueError("isi judul, pengantar, dan isi Tentang Kami")
    for name in links:
        url = fields.get(name)
        if url is not None and url != "":
            validate_https_url(url, name)


def validate_https_url(url, label):
    if not isinstance(url, str) or re.search(r"[\x00-\x20\x7f\\\s]", url):
        raise ValueError(f"{label} harus berupa URL tanpa spasi")
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username is not None:
        raise ValueError(f"{label}: gunakan alamat HTTPS lengkap tanpa kredensial")
    if parts.port == 0:
        raise ValueError(f"{label}: port HTTPS tidak valid")


def validate_project(path):
    fields = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
    if path.suffix != ".yaml" or not isinstance(fields, dict) or fields.keys() - {"nama", "ringkasan", "tujuan", "draft"}:
        raise ValueError("gunakan data YAML dari formulir Proyek")
    if type(fields.get("draft")) is not bool:
        raise ValueError("status draf harus dipilih secara eksplisit")
    if not fields["draft"]:
        for name in ("nama", "ringkasan", "tujuan"):
            if not isinstance(fields.get(name), str) or not fields[name].strip():
                raise ValueError(f"kolom {name} harus diisi sebelum terbit")
    url = fields.get("tujuan")
    if url:
        validate_https_url(url, "tautan proyek")


def main():
    inputs = (
        (MEDIA.rglob("*"), validate_upload),
        (Path("content/artikel").rglob("*"), validate_article),
        (Path("data/proyek").rglob("*"), validate_project),
        ([Path("content/tentang-kami/_index.md")], validate_about),
    )
    for files, validate in inputs:
        for path in sorted(files):
            if path.is_symlink():
                sys.exit(f"{path}: tautan simbolik tidak didukung")
            if path.is_dir() or path in {Path("content/artikel/_index.md"), Path("data/proyek/.gitkeep")}:
                continue
            try:
                validate(path)
            except (OSError, ValueError, yaml.YAMLError, Image.DecompressionBombError) as error:
                sys.exit(f"{path}: {error}")
    print("Kabar, proyek, Tentang Kami, dan media valid.")


if __name__ == "__main__":
    main()
