import argparse
import sys
from pathlib import Path

from resepy.core import DELIMITER_MAP, compose, convert, read_dsv, write_dsv

SUBCOMMANDS = {"convert", "compose"}


def resolve_delimiter(value: str) -> str:
    if value in DELIMITER_MAP.values():
        return value
    key = f".{value}"
    if key in DELIMITER_MAP:
        return DELIMITER_MAP[key]
    return value


def cmd_convert(argv: list[str]):
    parser = argparse.ArgumentParser(
        prog="resepy",
        description="resepy: convert between delimiter-separated formats",
    )
    parser.add_argument("input", nargs="?", help="Input file (omit for stdin)")
    parser.add_argument("output", nargs="?", help="Output file (omit for stdout)")
    parser.add_argument("-f", "--from", dest="from_delim", help="Input delimiter (csv, tsv, psv, ssv, or character)")
    parser.add_argument("-t", "--to", dest="to_delim", help="Output delimiter (csv, tsv, psv, ssv, or character)")
    parser.add_argument("-o", dest="output_alt", help="Output file (alternative to positional)")

    args = parser.parse_args(argv)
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


def cmd_compose(argv: list[str]):
    parser = argparse.ArgumentParser(
        prog="resepy compose",
        description="Compose multiple DSV files into one",
    )
    parser.add_argument("inputs", nargs="+", help="Input files to compose")
    parser.add_argument("-o", "--output", help="Output file (omit for stdout)")
    parser.add_argument("-d", "--delimiter", help="Delimiter (csv, tsv, psv, ssv, or character). Auto-detected from first file if omitted")
    parser.add_argument("--keep-headers", action="store_true", help="Keep headers from all files (default: only first file)")

    args = parser.parse_args(argv)
    parts = [Path(p) for p in args.inputs]
    delimiter = resolve_delimiter(args.delimiter) if args.delimiter else None

    if args.output is None:
        result = compose(parts, delimiter=delimiter, skip_header_after_first=not args.keep_headers)
        sys.stdout.write(result)
    else:
        compose(parts, Path(args.output), delimiter=delimiter, skip_header_after_first=not args.keep_headers)


def main():
    if len(sys.argv) < 2:
        print("usage: resepy [convert|compose] [options]\n\nDefault command is convert.", file=sys.stderr)
        sys.exit(1)

    subcmd = sys.argv[1]

    if subcmd == "compose":
        cmd_compose(sys.argv[2:])
    elif subcmd == "convert":
        cmd_convert(sys.argv[2:])
    else:
        # Default: treat everything as convert args
        cmd_convert(sys.argv[1:])


if __name__ == "__main__":
    main()
