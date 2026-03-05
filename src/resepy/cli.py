import argparse
import sys
from pathlib import Path

from resepy.core import DELIMITER_MAP, convert, guess_delimiter, read_dsv, write_dsv


def resolve_delimiter(value: str) -> str:
    if value in DELIMITER_MAP.values():
        return value
    key = f".{value}"
    if key in DELIMITER_MAP:
        return DELIMITER_MAP[key]
    return value


def main():
    parser = argparse.ArgumentParser(
        prog="resepy",
        description="resepy: convert between delimiter-separated formats",
    )
    parser.add_argument("input", nargs="?", help="Input file (omit for stdin)")
    parser.add_argument("output", nargs="?", help="Output file (omit for stdout)")
    parser.add_argument("-f", "--from", dest="from_delim", help="Input delimiter (csv, tsv, psv, or character)")
    parser.add_argument("-t", "--to", dest="to_delim", help="Output delimiter (csv, tsv, psv, or character)")
    parser.add_argument("-o", dest="output_alt", help="Output file (alternative to positional)")

    args = parser.parse_args()
    output = args.output or args.output_alt

    from_delim = resolve_delimiter(args.from_delim) if args.from_delim else None
    to_delim = resolve_delimiter(args.to_delim) if args.to_delim else None

    # stdin -> stdout
    if args.input is None:
        if from_delim is None or to_delim is None:
            parser.error("--from and --to are required when reading from stdin")
        rows = read_dsv(sys.stdin, from_delim)
        write_dsv(rows, sys.stdout, to_delim)
        return

    src = Path(args.input)

    if output is None:
        if to_delim is None:
            parser.error("--to is required when writing to stdout")
        result = convert(src, from_delimiter=from_delim, to_delimiter=to_delim)
        sys.stdout.write(result)
    else:
        convert(src, Path(output), from_delimiter=from_delim, to_delimiter=to_delim)


if __name__ == "__main__":
    main()
