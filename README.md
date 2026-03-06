# resepy

Lossless delimiter conversion for CSV, TSV, and any DSV.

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

```bash
# Extension-based inference
resepy input.csv output.tsv
resepy input.tsv output.csv

# Explicit delimiters
resepy input.csv --to tsv
cat data.csv | resepy --from csv --to tsv

# Any delimiter (e.g. pipe-separated)
resepy input.csv output.psv
resepy input.csv --to '|'
```

### Python module

```python
from pathlib import Path
from resepy import convert, read_dsv, write_dsv

# File to file
convert(Path("data.csv"), Path("data.tsv"))

# File to string
tsv_str = convert(Path("data.csv"), to_delimiter="\t")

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
