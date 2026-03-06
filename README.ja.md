# resepy

CSV, TSV, その他あらゆる区切り文字形式（DSV）の変換・結合ツール。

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

#### convert

```bash
# 拡張子から自動判定
resepy convert input.csv output.tsv
resepy convert input.tsv output.csv

# 明示的に指定
resepy convert input.csv --to tsv
cat data.csv | resepy convert --from csv --to tsv

# パイプ区切りなど任意のデリミタ
resepy convert input.csv output.psv
resepy convert input.csv --to '|'
```

#### compose

```bash
# 複数ファイルを結合（ヘッダーは先頭ファイルのみ）
resepy compose part1.csv part2.csv part3.csv -o merged.csv

# 標準出力へ
resepy compose parts/*.tsv

# 全ファイルのヘッダーを残す
resepy compose part1.csv part2.csv --keep-headers
```

### Python モジュール

```python
from pathlib import Path
from resepy import compose, convert, read_dsv, write_dsv

# 変換: ファイル → ファイル
convert(Path("data.csv"), Path("data.tsv"))

# 変換: ファイル → 文字列
tsv_str = convert(Path("data.csv"), to_delimiter="\t")

# 結合: 複数ファイルをマージ
compose([Path("part1.csv"), Path("part2.csv")], Path("merged.csv"))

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
