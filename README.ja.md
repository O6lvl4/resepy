# resepy

CSV, TSV, その他あらゆる区切り文字形式（DSV）を可逆的に変換するツール。

## インストール

```bash
# GitHub からインストール
pip install git+ssh://git@github.com/O6lvl4/resepy.git

# バージョン指定
pip install git+ssh://git@github.com/O6lvl4/resepy.git@v0.0.1

# ローカル開発
pip install -e .
```

## 使い方

### CLI

```bash
# 拡張子から自動判定
resepy input.csv output.tsv
resepy input.tsv output.csv

# 明示的に指定
resepy input.csv --to tsv
cat data.csv | resepy --from csv --to tsv

# パイプ区切りなど任意のデリミタ
resepy input.csv output.psv
resepy input.csv --to '|'
```

### Python モジュール

```python
from pathlib import Path
from resepy import convert, read_dsv, write_dsv

# ファイル → ファイル
convert(Path("data.csv"), Path("data.tsv"))

# ファイル → 文字列
tsv_str = convert(Path("data.csv"), to_delimiter="\t")

# 低レベルAPI
rows = read_dsv(Path("data.tsv"), delimiter="\t")
write_dsv(rows, Path("output.csv"), delimiter=",")
```

## 対応形式

| 拡張子 | 区切り文字 |
|--------|-----------|
| `.csv` | `,`       |
| `.tsv` | `\t`      |
| `.psv` | `\|`      |
| `.ssv` | `;`       |

`--from` / `--to` フラグや `delimiter` パラメータで任意の区切り文字も指定可能。

## ライセンス

MIT
