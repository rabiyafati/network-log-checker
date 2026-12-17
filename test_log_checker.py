from log_checker import find_problems, parse_line, read_log


def test_reads_a_valid_line():
    entry = parse_line("2026-12-16 09:14:02 R1 %LINK-3-UPDOWN: Interface down")
    assert entry["device"] == "R1"
    assert entry["level"] == 3
    assert entry["message"] == "Interface down"


def test_ignores_a_broken_line():
    assert parse_line("not a log line") is None


def test_finds_only_serious_problems():
    entries, skipped = read_log("sample.log")
    assert len(entries) == 10
    assert skipped == 1
    assert [e["level"] for e in find_problems(entries)] == [3, 2, 3, 1]
