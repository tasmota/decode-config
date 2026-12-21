"""
Tests for the python API of decode-config (requires pytest).

The tests work on a generated Tasmota configuration file, no Tasmota device
is needed.
"""

import logging
import sys

import pytest

import decode_config as dc


@pytest.fixture(name="configfile")
def fixture_configfile(tmp_path):
    """
    Tasmota configuration file with the settings of the newest supported
    Tasmota version
    """
    version, size, template = sorted(dc.SETTINGS, key=lambda setting: setting[0], reverse=True)[0]

    data = bytearray(size)
    for name, value in (("version", version), ("cfg_size", size)):
        fielddef = template[name]
        dc.set_fieldvalue(fielddef, data, dc.get_fielddef(fielddef)[2], value)

    for name, crc in (("cfg_crc", dc.get_settingcrc), ("cfg_crc32", dc.get_settingcrc32)):
        fielddef = template[name]
        addr = dc.get_fielddef(fielddef)[2]
        length = 2 if name == "cfg_crc" else 4
        data[addr:addr + length] = bytearray(length)
        dc.set_fieldvalue(fielddef, data, addr, crc(bytes(data)))

    configfile = tmp_path / "config.dmp"
    configfile.write_bytes(dc.decrypt_encrypt(bytes(data), has_header=False))
    return configfile


def test_load_config_returns_the_program_config(configfile):
    config = dc.load_config(str(configfile))

    assert set(config) >= {"encode", "decode", "header", "info", "valuemapping", "groupmapping"}
    assert config["info"]["template_size"] == len(config["decode"])
    assert config["groupmapping"]["cfg_size"] == config["info"]["template_size"]


def test_save_config_writes_the_mapping(configfile):
    assert dc.save_config(str(configfile), {"tele_period": 42}) is True

    assert dc.load_config(str(configfile))["groupmapping"]["tele_period"] == 42


def test_save_config_skips_identical_data(configfile):
    original = configfile.read_bytes()

    assert dc.save_config(str(configfile), {"tele_period": 0}) is False
    assert configfile.read_bytes() == original


def test_save_config_dryrun_leaves_the_source_untouched(configfile):
    original = configfile.read_bytes()

    assert dc.save_config(str(configfile), {"tele_period": 42}, dryrun=True) is True
    assert configfile.read_bytes() == original
    assert dc.load_config(str(configfile))["groupmapping"]["tele_period"] == 0


def test_save_config_is_idempotent(configfile):
    assert dc.save_config(str(configfile), {"tele_period": 42}) is True
    assert dc.save_config(str(configfile), {"tele_period": 42}) is False


def test_unknown_option_raises_argument_error(configfile):
    with pytest.raises(dc.DecodeConfigError) as error:
        dc.load_config(str(configfile), not_a_program_option=True)

    assert error.value.exit_code == dc.ExitCode.ARGUMENT_ERROR


def test_unknown_setting_raises_restore_error(configfile):
    with pytest.raises(dc.DecodeConfigError) as error:
        dc.save_config(str(configfile), {"no-such-setting": 1})

    assert error.value.exit_code == dc.ExitCode.RESTORE_DATA_ERROR


def test_api_errors_do_not_exit_the_calling_program():
    with pytest.raises(dc.DecodeConfigError):
        dc.load_config("http://127.0.0.1:1")


def test_api_logs_to_the_decode_config_logger(configfile, caplog):
    with caplog.at_level(logging.DEBUG, logger="decode_config"):
        dc.load_config(str(configfile), verbose=True)

    assert caplog.records
    assert {record.name for record in caplog.records} == {"decode_config"}


def test_api_restores_the_program_state(configfile):
    args, config, exit_code, log_handler = dc.ARGS, dc.CONFIG, dc.EXIT_CODE, dc.LOG_HANDLER

    dc.load_config(str(configfile))

    assert (dc.ARGS, dc.CONFIG, dc.EXIT_CODE, dc.LOG_HANDLER) == (args, config, exit_code, log_handler)


def test_command_line_interface_still_exits_with_a_return_code(configfile, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["decode-config.py", "-s", str(configfile)])

    with pytest.raises(SystemExit) as error:
        dc.main()

    assert error.value.code == dc.ExitCode.OK
