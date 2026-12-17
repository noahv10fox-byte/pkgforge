import os, subprocess, sys
from pkgforge.cli import main


def test_install(tmp_path, monkeypatch):
    reg_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "examples", "registry"))
    if not os.path.exists(os.path.join(reg_root, "foo")):
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "examples", "gen_registry.py")], check=True)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PKGFORGE_REGISTRY", reg_root)
    import sys as _sys
    _sys.argv = ["pkgforge", "init"]
    main()
    _sys.argv = ["pkgforge", "add", "bar", "*"]
    main()
    _sys.argv = ["pkgforge", "install"]
    main()
    assert (tmp_path / "installed" / "bar").exists()
    assert (tmp_path / "installed" / "foo").exists()
    assert (tmp_path / "pkgforge.lock").exists()