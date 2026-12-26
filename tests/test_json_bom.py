"""Regression tests: JSON restore files saved with a UTF-8 BOM (e.g. by Windows editors)."""
import importlib.util
import os
import struct
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "decode-config.py")


def _load_module():
    spec = importlib.util.spec_from_file_location("decode_config", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    argv = sys.argv
    sys.argv = [SCRIPT]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module


@pytest.fixture(scope="module")
def dc():
    return _load_module()


def _write_dmp(dc, path):
    """Create a minimal, valid (ESP8266, Tasmota 11.0.0) configuration dump."""
    data = bytearray(4096)
    struct.pack_into("<L", data, 0x008, 0x0B000000)  # version
    struct.pack_into("<H", data, 0x002, 4096)  # cfg_size
    struct.pack_into("<H", data, 0x00E, dc.get_settingcrc(bytes(data)))
    struct.pack_into("<L", data, 0xFFC, dc.get_settingcrc32(bytes(data)))
    with open(path, "wb") as fp:
        fp.write(dc.decrypt_encrypt(bytes(data)))


def _run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


@pytest.mark.parametrize("prefix", [b"", b"\xef\xbb\xbf"], ids=["plain", "utf8-bom"])
def test_get_filetype_json(dc, tmp_path, prefix):
    path = tmp_path / "config.json"
    path.write_bytes(prefix + b'{"header": {}}\r\n')
    assert dc.get_filetype(str(path)) == dc.FileType.JSON


def test_restore_json_with_bom(dc, tmp_path):
    dmp = tmp_path / "source.dmp"
    _write_dmp(dc, dmp)
    plain = tmp_path / "plain.json"
    result = _run("-f", str(dmp), "-o", str(plain))
    assert result.returncode == 0, result.stdout + result.stderr

    bom = tmp_path / "bom.json"
    bom.write_bytes(b"\xef\xbb\xbf" + plain.read_bytes())
    out = tmp_path / "out.json"
    expected = _run("-f", str(dmp), "-i", str(plain), "-o", str(out))
    result = _run("-f", str(dmp), "-i", str(bom), "-o", str(out))
    assert "invalid JSON" not in result.stdout + result.stderr
    assert (result.returncode, result.stdout.replace("bom.json", "plain.json")) == (
        expected.returncode,
        expected.stdout,
    )
