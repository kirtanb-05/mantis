from mantis import __version__
from mantis.cli import main


def test_version_is_set():
    assert __version__ == "0.1.0"


def test_cli_help_runs():
    # No args should print help and exit cleanly.
    assert main([]) == 0
