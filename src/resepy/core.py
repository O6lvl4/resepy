import csv
import io
from pathlib import Path

DELIMITER_MAP = {
    ".csv": ",",
    ".tsv": "\t",
    ".psv": "|",
    ".ssv": ";",
}


def guess_delimiter(path: Path) -> str:
    ext = path.suffix.lower()
    if ext not in DELIMITER_MAP:
        raise ValueError(f"Unknown extension: {ext}. Use --from/--to to specify delimiter.")
    return DELIMITER_MAP[ext]


def read_dsv(src: Path | io.TextIOBase, delimiter: str) -> list[list[str]]:
    if isinstance(src, Path):
        with open(src, newline="", encoding="utf-8") as f:
            return list(csv.reader(f, delimiter=delimiter))
    return list(csv.reader(src, delimiter=delimiter))


def write_dsv(rows: list[list[str]], dst: Path | io.TextIOBase, delimiter: str) -> None:
    if isinstance(dst, Path):
        with open(dst, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, delimiter=delimiter).writerows(rows)
    else:
        csv.writer(dst, delimiter=delimiter).writerows(rows)


def convert(
    src: Path,
    dst: Path | None = None,
    *,
    from_delimiter: str | None = None,
    to_delimiter: str | None = None,
) -> str | None:
    from_delim = from_delimiter or guess_delimiter(src)
    rows = read_dsv(src, from_delim)

    if dst is None:
        if to_delimiter is None:
            raise ValueError("Either dst path or --to delimiter is required.")
        out = io.StringIO()
        write_dsv(rows, out, to_delimiter)
        return out.getvalue()

    to_delim = to_delimiter or guess_delimiter(dst)
    write_dsv(rows, dst, to_delim)
    return None


def compose(
    parts: list[Path],
    dst: Path | None = None,
    *,
    delimiter: str | None = None,
    skip_header_after_first: bool = True,
) -> str | None:
    if not parts:
        raise ValueError("No input files provided.")

    delim = delimiter or guess_delimiter(parts[0])
    all_rows: list[list[str]] = []

    for i, part in enumerate(parts):
        rows = read_dsv(part, delim)
        if i > 0 and skip_header_after_first and rows:
            rows = rows[1:]
        all_rows.extend(rows)

    if dst is None:
        out = io.StringIO()
        write_dsv(all_rows, out, delim)
        return out.getvalue()

    write_dsv(all_rows, dst, delim)
    return None
