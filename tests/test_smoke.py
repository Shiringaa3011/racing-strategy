import racing_strategy


def test_package_imports_and_exposes_version() -> None:
    assert isinstance(racing_strategy.__version__, str)
    assert racing_strategy.__version__ != "0.0.0", "package must be installed (run `uv sync`)"
