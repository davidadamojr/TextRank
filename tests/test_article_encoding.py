from click.testing import CliRunner
import pytest

import main


@pytest.mark.parametrize("command, extractor", [
    ("extract-summary", "extract_sentences"),
    ("extract-phrases", "extract_key_phrases"),
])
def test_cli_reads_utf8_articles(tmp_path, monkeypatch, command, extractor):
    text = "Café — 東京"
    path = tmp_path / "article.txt"
    path.write_bytes(text.encode("utf-8"))
    received = []
    monkeypatch.setattr(main.textrank, extractor, received.append)
    result = CliRunner().invoke(main.cli, [command, str(path)])
    assert result.exit_code == 0, result.output
    assert received == [text]
