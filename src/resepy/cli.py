import argparse
import sys
from pathlib import Path

from resepy.core import DELIMITER_MAP, compose, convert, read_dsv, write_dsv


def resolve_delimiter(value: str) -> str:
    if value in DELIMITER_MAP.values():
        return value
    key = f".{value}"
    if key in DELIMITER_MAP:
        return DELIMITER_MAP[key]
    return value


def cmd_convert(args):
    output = args.output or args.output_alt
    from_delim = resolve_delimiter(args.from_delim) if args.from_delim else None
    to_delim = resolve_delimiter(args.to_delim) if args.to_delim else None

    # stdin -> stdout
    if args.input is None:
        if from_delim is None or to_delim is None:
            print("error: --from and --to are required when reading from stdin", file=sys.stderr)
            sys.exit(1)
        rows = read_dsv(sys.stdin, from_delim)
        write_dsv(rows, sys.stdout, to_delim)
        return

    src = Path(args.input)

    if output is None:
        if to_delim is None:
            print("error: --to is required when writing to stdout", file=sys.stderr)
            sys.exit(1)
        result = convert(src, from_delimiter=from_delim, to_delimiter=to_delim)
        sys.stdout.write(result)
    else:
        convert(src, Path(output), from_delimiter=from_delim, to_delimiter=to_delim)


def cmd_compose(args):
    parts = [Path(p) for p in args.inputs]
    delimiter = resolve_delimiter(args.delimiter) if args.delimiter else None
    output = args.output

    if output is None:
        result = compose(parts, delimiter=delimiter, skip_header_after_first=not args.keep_headers)
        sys.stdout.write(result)
    else:
        compose(parts, Path(output), delimiter=delimiter, skip_header_after_first=not args.keep_headers)


def main():
    parser = argparse.ArgumentParser(
        prog="resepy",
        description="resepy: convert and compose delimiter-separated files",
    )
    subparsers = parser.add_subparsers(dest="command")

    # convert
    p_convert = subparsers.add_parser("convert", help="Convert between delimiter formats")
    p_convert.add_argument("input", nargs="?", help="Input file (omit for stdin)")
    p_convert.add_argument("output", nargs="?", help="Output file (omit for stdout)")
    p_convert.add_argument("-f", "--from", dest="from_delim", help="Input delimiter (csv, tsv, psv, ssv, or character)")
    p_convert.add_argument("-t", "--to", dest="to_delim", help="Output delimiter (csv, tsv, psv, ssv, or character)")
    p_convert.add_argument("-o", dest="output_alt", help="Output file (alternative to positional)")

    # compose
    p_compose = subparsers.add_parser("compose", help="Compose multiple DSV files into one")
    p_compose.add_argument("inputs", nargs="+", help="Input files to compose")
    p_compose.add_argument("-o", "--output", help="Output file (omit for stdout)")
    p_compose.add_argument("-d", "--delimiter", help="Delimiter (csv, tsv, psv, ssv, or character). Auto-detected from first file if omitted")
    p_compose.add_argument("--keep-headers", action="store_true", help="Keep headers from all files (default: only first file)")

    args = parser.parse_args()

    if args.command == "convert":
        cmd_convert(args)
    elif args.command == "compose":
        cmd_compose(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
