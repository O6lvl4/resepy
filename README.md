# resepy

Convert and compose delimiter-separated files (CSV, TSV, and any DSV).

## Install

```bash
# From GitHub
pip install git+ssh://git@github.com/O6lvl4/resepy.git

# Pin to a specific version
pip install git+ssh://git@github.com/O6lvl4/resepy.git@v0.0.1

# Local development
pip install -e .
```

## Usage

### CLI

#### convert

```bash
# Extension-based inference
resepy convert input.csv output.tsv
resepy convert input.tsv output.csv

# Explicit delimiters
resepy convert input.csv --to tsv
cat data.csv | resepy convert --from csv --to tsv

# Any delimiter (e.g. pipe-separated)
resepy convert input.csv output.psv
resepy convert input.csv --to '|'
```

#### compose

```bash
# Merge multiple files (headers from first file only)
resepy compose part1.csv part2.csv part3.csv -o merged.csv

# Output to stdout
resepy compose parts/*.tsv

# Keep all headers
resepy compose part1.csv part2.csv --keep-headers
```

### Python module

```python
from pathlib import Path
from resepy import compose, convert, read_dsv, write_dsv

# Convert: file to file
convert(Path("data.csv"), Path("data.tsv"))

# Convert: file to string
tsv_str = convert(Path("data.csv"), to_delimiter="\t")

# Compose: merge multiple files
compose([Path("part1.csv"), Path("part2.csv")], Path("merged.csv"))

# Low-level API
rows = read_dsv(Path("data.tsv"), delimiter="\t")
write_dsv(rows, Path("output.csv"), delimiter=",")
```

## Supported formats

| Extension | Delimiter |
|-----------|-----------|
| `.csv`    | `,`       |
| `.tsv`    | `\t`      |
| `.psv`    | `\|`      |
| `.ssv`    | `;`       |

Custom delimiters can be specified via `--from` / `--to` flags or the `delimiter` parameter.

## License

MIT
