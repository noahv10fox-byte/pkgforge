import os, json, subprocess, sys
import pytest
from pkgforge.registry import load_registry
from pkgforge.resolver import resolve


def test_resolve(tmp_path, monkeypatch):
    reg_root = os.path.join(os.path.dirname(__file__), "..", "examples", "registry")
    if not os.path.exists(os.path.join(reg_root, "foo")):
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "examples", "gen_registry.py")], check=True)
    monkeypatch.setenv("PKGFORGE_REGISTRY", os.path.abspath(reg_root))
    reg = load_registry()
    resolved = resolve({"bar": ["*"]}, reg)
    assert resolved is not None
    assert resolved["bar"] == "1.0.0"
    assert "foo" in resolved