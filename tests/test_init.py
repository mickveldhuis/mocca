import sys

import pytest

from mocca.main import main


@pytest.mark.parametrize("args", [[], ["--config", "observatory/scope.toml"]])
def test_init_creates_config_and_exits(tmp_path, monkeypatch, config_path, args):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["mocca", "init", *args])
    main()
    output = tmp_path / (args[1] if args else "mocca.toml")
    assert output.read_bytes() == config_path.read_bytes()
    assert list(tmp_path.rglob("*.toml")) == [output]

    output.write_text("# local edits\n")
    main()
    assert output.read_text() == "# local edits\n"
