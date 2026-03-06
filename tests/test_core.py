import tempfile
from pathlib import Path

from resepy import convert, read_dsv, write_dsv


def test_csv_to_tsv():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
        f.write("name,age,city\nalice,30,tokyo\nbob,25,osaka\n")
        src = Path(f.name)

    dst = src.with_suffix(".tsv")
    convert(src, dst)

    rows = read_dsv(dst, "\t")
    assert rows == [["name", "age", "city"], ["alice", "30", "tokyo"], ["bob", "25", "osaka"]]

    src.unlink()
    dst.unlink()


def test_tsv_to_csv():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".tsv", delete=False, encoding="utf-8") as f:
        f.write("name\tage\tcity\nalice\t30\ttokyo\n")
        src = Path(f.name)

    dst = src.with_suffix(".csv")
    convert(src, dst)

    rows = read_dsv(dst, ",")
    assert rows == [["name", "age", "city"], ["alice", "30", "tokyo"]]

    src.unlink()
    dst.unlink()


def test_convert_to_stdout():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
        f.write("a,b\n1,2\n")
        src = Path(f.name)

    result = convert(src, to_delimiter="\t")
    assert result == "a\tb\r\n1\t2\r\n"

    src.unlink()


def test_csv_with_comma_in_value():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
        f.write('name,address\nalice,"tokyo, japan"\n')
        src = Path(f.name)

    dst = src.with_suffix(".tsv")
    convert(src, dst)

    rows = read_dsv(dst, "\t")
    assert rows == [["name", "address"], ["alice", "tokyo, japan"]]

    # round-trip back to csv
    dst2 = src.with_suffix(".round.csv")
    convert(dst, dst2)
    rows2 = read_dsv(dst2, ",")
    assert rows2 == [["name", "address"], ["alice", "tokyo, japan"]]

    src.unlink()
    dst.unlink()
    dst2.unlink()


def test_csv_to_ssv():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
        f.write("name,age,city\nalice,30,tokyo\n")
        src = Path(f.name)

    dst = src.with_suffix(".ssv")
    convert(src, dst)

    rows = read_dsv(dst, ";")
    assert rows == [["name", "age", "city"], ["alice", "30", "tokyo"]]

    src.unlink()
    dst.unlink()


def test_ssv_to_csv():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ssv", delete=False, encoding="utf-8") as f:
        f.write("name;age;city\nalice;30;tokyo\n")
        src = Path(f.name)

    dst = src.with_suffix(".csv")
    convert(src, dst)

    rows = read_dsv(dst, ",")
    assert rows == [["name", "age", "city"], ["alice", "30", "tokyo"]]

    src.unlink()
    dst.unlink()


def test_ssv_with_semicolon_in_value():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ssv", delete=False, encoding="utf-8") as f:
        f.write('name;note\nalice;"hello; world"\n')
        src = Path(f.name)

    dst = src.with_suffix(".tsv")
    convert(src, dst)

    rows = read_dsv(dst, "\t")
    assert rows == [["name", "note"], ["alice", "hello; world"]]

    src.unlink()
    dst.unlink()
