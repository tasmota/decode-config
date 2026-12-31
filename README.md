# decode-config

Convert, backup and restore configuration data of devices flashed with [Tasmota firmware](https://github.com/arendst/Tasmota).

<!-- markdownlint-disable MD033 -->
<img src="https://github.com/tasmota/decode-config/blob/master/media/pic/decode-config.png" alt="Overview" title="decode-config Overview" width="600">

[![master](https://img.shields.io/badge/master-v16.1.0.0-blue.svg)](https://github.com/tasmota/decode-config/tree/master)
[![GitHub download](https://img.shields.io/github/downloads/tasmota/decode-config/total.svg)](https://github.com/tasmota/decode-config/releases/latest)
[![PyPI version](https://badge.fury.io/py/decode-config.svg)](https://badge.fury.io/py/decode-config)
![PyPI downloads](https://img.shields.io/pypi/dm/decode-config?label=pypi%20downloads)
[![License](https://img.shields.io/github/license/tasmota/decode-config.svg)](LICENSE)

Tasmota stores its configuration in a binary format that is protected by a checksum. **decode-config** turns this data into a readable and editable format and writes it back.

Features:

* Read/write directly from online devices (via HTTP or MQTT) or from offline files in binary format.
* Readable and editable [JSON](http://www.json.org/) format for backup/restore.
* Process subsets of the configuration data.
* Convert data between Tasmota versions (from v5.10.0 onwards, in both directions).
* Generate a list of [Tasmota commands](https://tasmota.github.io/docs/Commands/#commands-list) for most of the configuration data.

If you like **decode-config**, give it a star or fork it and contribute:

[![GitHub stars](https://img.shields.io/github/stars/tasmota/decode-config.svg?style=social&label=Star)](https://github.com/tasmota/decode-config/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/tasmota/decode-config.svg?style=social&label=Fork)](https://github.com/tasmota/decode-config/network)
[![PayPal](https://img.shields.io/badge/donate-PayPal-0070BA?logo=paypal)](https://paypal.me/NorbertRichterDE)
[![Buy Me A Coffee](https://img.shields.io/badge/donate-Buy%20Me%20A%20Coffee-FFDD00?logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/curzon01)

Comparison of **decode-config** JSON backups and the [.dmp](#dmp-format) files created by Tasmota "*Backup Configuration*" / "*Restore Configuration*":

| Configuration          | decode-config JSON file | Tasmota *.dmp file |
|:-----------------------|:-----------------------:|:------------------:|
| encrypted              |           No            |        Yes         |
| readable               |           Yes           |         No         |
| editable               |           Yes           |         No         |
| batch processing       |           Yes           |         No         |
| Backup/Restore subsets |           Yes           |         No         |

**decode-config** is compatible with all [Tasmota](https://github.com/arendst/Tasmota) versions from v5.10.0 up to the current one.

## Development

Use the latest development version of decode-config only if you also use the latest development version of Tasmota.

[![development version](https://img.shields.io/badge/development-v16.1.0.2-blue.svg)](https://github.com/tasmota/decode-config/tree/development)

## Table of contents

<details>
  <summary>Contents</summary>

* [Installation](#installation)
* [Quick start](#quick-start)
* [Tasmota source](#tasmota-source)
  * [Binary file (offline)](#binary-file-offline)
  * [HTTP connection (online)](#http-connection-online)
  * [MQTT transmission (online)](#mqtt-transmission-online)
* [Output](#output)
  * [JSON format](#json-format)
  * [Tasmota command format](#tasmota-command-format)
  * [Filter by groups](#filter-by-groups)
  * [Driver and sensor setting files](#driver-and-sensor-setting-files)
* [Backup and restore](#backup-and-restore)
  * [Save a backup](#save-a-backup)
  * [Restore a backup](#restore-a-backup)
  * [Filename macros](#filename-macros)
  * [File extensions](#file-extensions)
  * [Dry run](#dry-run)
* [Parameter file](#parameter-file)
* [Examples](#examples)
* [File formats](#file-formats)
* [Program parameter](#program-parameter)
  * [Obsolete parameters](#obsolete-parameters)
* [Generated Tasmota commands](#generated-tasmota-commands)
* [Program return codes](#program-return-codes)
</details>

## Installation

**decode-config** is a [Python](https://www.python.org) 3 program. Alternatively, download a ready-made binary from [Releases](https://github.com/tasmota/decode-config/releases) to run it without Python.

### Python prerequisite

* Linux: `sudo apt-get install python3 python3-pip`
* Windows: install [Python 3.x for Windows](https://www.python.org/downloads/windows/)
* macOS: install [Python 3.x for macOS](https://www.python.org/downloads/mac-osx/)

### Install from PyPI

```shell
pip install decode-config
```

### Manual installation

Only needed to run **decode-config.py** from the [development branch](https://github.com/tasmota/decode-config/tree/development). Install the required modules and start the script:

```shell
python -m pip install -r requirements.txt
python decode-config.py
```

#### Using a virtual environment (recommended)

A [virtual environment](https://docs.python.org/3/library/venv.html) (venv) keeps the required modules in a separate directory. This avoids version conflicts with other Python programs, does not modify the system Python (some Linux distributions refuse `pip install` there) and can be removed by simply deleting its directory.

```shell
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python decode-config.py
```

Activate the environment again (`source .venv/bin/activate`) in every new shell before running **decode-config.py**; `deactivate` leaves it.

The program has no graphical user interface; run it from the command line.

## Quick start

Run the program without any parameter to get a short help:

<!-- markdownlint-capture -->
<!-- markdownlint-disable MD031 -->
```bash
decode-config.py
```

```help
usage: decode-config.py [-s <filename|host|url>] [-p <password>]
                        [--fulltopic <topic>] [--cafile <file>]
                        [--certfile <file>] [--keyfile <file>] [--insecure]
                        [--keepalive <sec>] [-i <restorefile>]
                        [-o <backupfile>] [-t json|bin|dmp] [-E] [-e] [-F]
                        [--json-indent <indent>] [--json-compact]
                        [--json-show-pw] [--json-header]
                        [--cmnd-indent <indent>] [--cmnd-groups]
                        [--cmnd-sort] [--cmnd-use-rule-concat]
                        [--cmnd-use-backlog] [-c <configfile>] [-S]
                        [-T json|cmnd|command]
                        [-g <groupname> [<groupname> ...]] [-w] [--dry-run]
                        [-h] [-H] [-v] [-V]
```

The only mandatory parameter is a [Tasmota source](#tasmota-source). Without further parameters the configuration is printed as JSON:

```bash
decode-config --source tasmota-4281 --password "myPaszxwo!z"
```

```json
{"altitude": 112, "baudrate": 115200, "blinkcount": 10, "blinktime": 10,...
"ws_width": [1, 3, 5]}
```

Use `--json-indent <n>` for pretty printing:

```bash
decode-config --source tasmota-4281 --password "myPaszxwo!z" --json-indent 2
```

```json
{
  "altitude": 112,
  "baudrate": 115200,
  "blinkcount": 10,
  "blinktime": 10,
  ...
  "ws_width": [
    1,
    3,
    5
  ]
}
```

> **Note**  
The JSON keys are the internal names of the `Settings` struct in Tasmota's [tasmota_types.h](https://github.com/arendst/Tasmota/blob/master/tasmota/include/tasmota_types.h). They differ from the names of the [Tasmota commands](https://tasmota.github.io/docs/Commands/), but most are self-describing.

For advanced help use `-H` or `--full-help` (see [Program parameter](#program-parameter)). Parameters from older versions still work (see [Obsolete parameters](#obsolete-parameters)).

## Tasmota source

`--source` (`-s`) selects where the configuration is read from and written to: an offline file or an online Tasmota device accessed via HTTP or MQTT.

### Binary file (offline)

A Tasmota configuration file (extension `.dmp`). Pass the filename or a [file URL](https://en.wikipedia.org/wiki/URL):

```bash
decode-config --source tasmota-4281.dmp
decode-config -s file://path/to/tasmota-4281.dmp
```

### HTTP connection (online)

An online Tasmota device. **decode-config** needs network access to the device, and the [Tasmota web server](https://tasmota.github.io/docs/Commands/#webserver) must run in admin mode (`WebServer 2`).

Specify hostname, IP address or [URL](https://en.wikipedia.org/wiki/URL). A password, username and port can be part of the URL or be passed separately with `--password`, `--username` and `--port`:

```bash
decode-config --source tasmota-4281
decode-config -s 192.168.10.92
decode-config --source http://tasmota-4281 --password myPaszxwo!z
decode-config --source http://admin:myPaszxwo!z@tasmota-4281:8000
```

An appended URL path (e.g. `/cs?`) is ignored.

### MQTT transmission (online)

An online Tasmota device that is reached through its MQTT server. **decode-config** only needs access to the MQTT server, not to the device's network.

Specify the MQTT server (optionally with username and password) and the Tasmota topic:

* Username and password for the MQTT server must be part of the URL. `--password` has a different meaning here: it is the Tasmota MQTT password (`MqttPassword`), needed only if it differs from the one used for the **decode-config** connection.
* The topic is either the URL path or the `--fulltopic` parameter. It must be the full topic of the device without a trailing command or result part. A *cmnd*, *stat* or *tele* prefix or the placeholder `%prefix%` is allowed:  
  valid: `%prefix%/tasmota-4281`, `tele/tasmota-4281`  
  invalid: `cmnd/tasmota-4281/POWER`, `tele/tasmota-4281/STATE`
* Use `mqtts://` for an SSL/TLS connection and `mqtt://` for an unencrypted one.
* For own certificates use `--cafile`, `--certfile` and `--keyfile`. To skip the verification of the server hostname use `--insecure`.

```bash
decode-config --source mqtts://mybroker.example.com/%prefix%/tasmota-4281
decode-config --source mqtts://mybroker.example.com:8883/tele/tasmota-4281
decode-config --source mqtts://mqttuser:myBrokerPaszxwo!z@mybroker.example.com --fulltopic tele/tasmota-4281
decode-config --source mqtts://mqttuser:myBrokerPaszxwo!z@mybroker.example.com/tele/tasmota-4281 --password myTasmotaMQTTPaszxwo!z
decode-config --source mqtt://mqttuser:myBrokerPaszxwo!z@mybroker.example.com/tele/tasmota-4281
```

## Output

The configuration is printed to the console by default. With a backup or restore parameter the output is suppressed; force it with `--output` (`-S`). Choose the format with `--output-format` (`-T`):

* `json` (default): identical to the [JSON backup file](#json-format-1)
* `cmnd` (or `command`): [Tasmota commands](#tasmota-command-format)

### JSON format

```bash
decode-config -c my.conf -s tasmota-4281 --group Wifi
```

```json
{
  ...
  "hostname": "%s-%04d",
  "ip_address": [
    "0.0.0.0",
    "192.168.12.1",
    "255.255.255.0",
    "192.168.12.1"
  ],
  "ntp_server": [
    "ntp.localnet.home",
    "ntp2.localnet.home",
    "192.168.12.1"
  ],
  "sta_active": 0,
  "sta_config": 5,
  "sta_pwd": [
    "myWlAnPaszxwo!z",
    "myWlAnPaszxwo!z2"
  ],
  "sta_ssid": [
    "wlan.1",
    "my-wlan"
  ],
  "web_password": "myPaszxwo!z",
  "webserver": 2
  ...
}
```

The JSON output can be processed directly, e.g. with `jq`:

```bash
decode-config -c my.conf -s tasmota-4281 | jq '.ntp_server'
```

### Tasmota command format

**decode-config** translates most of the configuration into Tasmota [web console commands](https://tasmota.github.io/docs/Commands/). See [Generated Tasmota commands](#generated-tasmota-commands) for the supported commands.

```bash
decode-config -c my.conf -s tasmota-4281 --group Wifi --output-format cmnd
```

```conf
# Wifi:
  AP 0
  Hostname %s-%04d
  IPAddress1 0.0.0.0
  IPAddress2 192.168.12.1
  IPAddress3 255.255.255.0
  IPAddress4 192.168.12.1
  NtpServer1 ntp.localnet.home
  NtpServer2 ntp2.localnet.home
  NtpServer3 192.168.12.1
  Password1 myWlAnPaszxwo!z
  Password2 myWlAnPaszxwo!z2
  SSId1 wlan.1
  SSId2 my-wlan
  WebPassword myPaszxwo!z
  WebServer 2
  WifiConfig 5
```

#### Using `Backlog`

`--cmnd-use-backlog` combines commands of the same name with Tasmota's `Backlog`. This is especially useful for `SetOptionxx`, `WebSensorxx`, `Sensorxx`, `Memxx`, `Gpioxx` and more:

```conf
# Wifi:
  AP 0
  Hostname %s-%04d
  Backlog IPAddress1 0.0.0.0;IPAddress2 192.168.12.1;IPAddress3 255.255.255.0;IPAddress4 192.168.12.1
  Backlog NtpServer1 ntp.localnet.home;NtpServer2 ntp2.localnet.home;NtpServer3 192.168.12.1
  Backlog Password1 myWlAnPaszxwo!z;Password2 myWlAnPaszxwo!z2
  Backlog SSId1 wlan.1;SSId2 my-wlan
  WebPassword myPaszxwo!z
  WebServer 2
  WifiConfig 5
```

### Filter by groups

Most configuration data is assigned to a functional group, similar to the categories in the [Tasmota command documentation](https://tasmota.github.io/docs/Commands/). Use `-g` / `--group` to limit the output to one or more groups. The filter applies to every output (screen or JSON backup file) but not to `.dmp` and `.bin` files, which always contain the entire configuration.

Available groups: `Control`, `Display`, `Domoticz`, `Hdmi`, `Internal`, `Knx`, `Light`, `Management`, `Mqtt`, `Power`, `Rf`, `Rules`, `Sensor`, `Serial`, `Setoption`, `Settings`, `Shutter`, `System`, `Telegram`, `Timer`, `Usf`, `Wifi`, `Zigbee`

```bash
decode-config -s tasmota-4281 -c my.conf --output-format cmnd --group Control Management Mqtt Wifi
```

### Driver and sensor setting files

A Tasmota backup (`.dmp`) can contain driver and sensor setting files appended to the 4096 bytes of configuration data (`/.drvsetNNN`, `/.snssetNNN`). **decode-config** decodes them into the JSON key `settings`, one entry per file:

| File | Tasmota driver |
|:-----|:---------------|
| `/.drvset000` | file system driver (JSON text, shown as JSON object) |
| `/.drvset003` | ESP32 energy |
| `/.drvset027` | ESP32 shutter |
| `/.drvset086` | Sonoff SPM |
| `/.drvset087` | Sonoff TM1621 |
| `/.snsset083` | NeoPool |
| `/.snsset114` | AMSx915 |

* A file is decoded only if its size matches the structure of the Tasmota version of the backup; otherwise it is kept as Base64 data.
* On restore only changed members are written; the file checksum is recalculated. Unchanged files stay byte-identical.
* The Tasmota commands of these files are generated as well (see `--output-format cmnd`, also with `-g Power`, `-g Shutter` etc.). If a file provides a command, a command of the same name from the normal configuration area is ignored.
* Current Tasmota versions include only the `.drvset000`..`.drvset128` files in the backup, so `.snssetNNN` files are decoded only if present.

## Backup and restore

### Save a backup

Use `--backup-file` (`-o`) to save a device or `.dmp` file to a backup file. The parameter can be repeated to create several files with different names or formats at once:

```bash
decode-config -c my.conf -s tasmota-4281 -o Config_@d_@v -o Backup_@H.json -o Backup_@H.dmp
```

creates

* `Config_Tasmota_16.1.json` (JSON)
* `Backup_tasmota-4281.json` (JSON)
* `Backup_tasmota-4281.dmp` (Tasmota configuration file)

### Restore a backup

Use `--restore-file` (`-i`) to write a backup file back to the source:

```bash
decode-config -c my.conf -s tasmota-4281 --restore-file Config_Tasmota_16.1
```

The [filename macros](#filename-macros) work here as well, so the same name can be used for backup and restore:

```bash
decode-config -c my.conf -s tasmota-4281 --restore-file Config_@d_@v
```

> **Note**  
Macros in restore filenames are resolved from the current data of the device or file before the restore. They only work if that data has not changed since the backup.

#### Restore a subset of data

JSON backup files may contain only a subset of the configuration. To change only the location, create `location.json`:

```json
{
  "altitude": 0,
  "latitude": 48.85836,
  "longitude": 2.294442
}
```

and restore it:

```bash
decode-config -c my.conf -s tasmota-4281 -i location
```

Subsets are a convenient way to keep personal standard configurations that you reuse for new Tasmota devices.

> **Note**  
For ESP32 devices always keep the key `config_version` in a JSON subset, otherwise an error states that the file is for ESP82xx.

> **Hint**  
Keep the JSON valid. When removing content, also remove the last comma on the same indent level:  
invalid (comma after the last entry): <pre>{
  "latitude": 48.85836,
  "longitude": 2.294442,
}</pre>valid: <pre>{
  "latitude": 48.85836,
  "longitude": 2.294442
}</pre>

### Filename macros

Backup and restore filenames can contain these placeholders:

| Macro | Replaced by | Usable in |
|:-----:|:------------|:----------|
| `@v` | Tasmota version | backup, restore |
| `@d` | device name | backup, restore |
| `@f` | first friendly name | backup, restore |
| `@h` | hostname from the configuration data¹ | backup, restore |
| `@H` | live hostname of the device² (HTTP sources only) | backup, restore |
| `@t` | topic | backup, restore |
| `@F` | filename of the MQTT request (MQTT sources only), usually the name Tasmota uses when saving the configuration in the web UI | backup |

¹ The hostname configured with the Tasmota command `Hostname` (default `%s-%04d`). It is not the network hostname, because that is not available when working with files. If it contains `%`, `@h` is not replaced.  
² The network hostname of the device. It can differ from the configured hostname, which can contain macros. Not available when using a file as source.

### File extensions

The file type is selected from the content and the `--backup-type` (`-t`) parameter, so you normally do not need to add an extension:

* Without extension, `.dmp`, `.bin` or `.json` is appended depending on the backup type (`json` is the default).
* If the filename already has one of these extensions and `--backup-type` is omitted, the type is derived from the extension.

Use `--no-extension` (`-e`) to disable the automatic extension (together with `--backup-type` if needed).

| Command | Result |
|:--------|:-------|
| `-o tasmota-4281.bin` | same as `-t bin -o tasmota-4281`; creates `tasmota-4281.bin` |
| `-i tasmota-4281` | restores `tasmota-4281.json` |
| `--no-extension -i tasmota-4281` | fails if the file `tasmota-4281` does not exist |
| `--no-extension -o tasmota-4281` | creates a JSON file named `tasmota-4281` |

### Dry run

`--dry-run` runs the complete process but writes nothing to the device or to a file:

```bash
decode-config -s tasmota-4281 -i backupfile --dry-run
```

## Parameter file

Frequently used parameters can be stored in a parameter file (recommended extension `.conf`). Write each `--` parameter without the dashes into the file, optionally grouped in `[sections]` (ignored, only for readability):

```conf
[source]
username = admin
password = myPaszxwo!z

[JSON]
json-indent 2
```

Pass the file with `-c`:

```bash
decode-config -c my.conf -s tasmota-4281
```

Command line parameters override those from the file:

```bash
decode-config -c my.conf -s tasmota-4281 --json-indent 4
```

For the file syntax see [ConfigArgParse](https://pypi.org/project/ConfigArgParse/).

## Examples

### Tasmota configuration files via HTTP

The device is `tasmota-2f5d44-4281`.

```bash
# backup, file format selected by parameter
decode-config -c my.conf -s tasmota-2f5d44-4281 --backup-type dmp --backup-file Config_@d_@v

# backup, file format selected by extension
decode-config -c my.conf -s tasmota-2f5d44-4281 --backup-file Config_@d_@v.dmp

# restore
decode-config -c my.conf -s http://tasmota-2f5d44-4281 --restore-file Config_@d_@v.dmp
```

### JSON files via MQTT

MQTT server `mybroker.example.com`, user `mqttuser`, password `myBrokerPaszxwo!z`, topic `tele/tasmota_2F5D44`.

```bash
# backup over an unencrypted connection on port 42110
decode-config -s mqtt://mqttuser:myBrokerPaszxwo!z@mybroker.example.com:42110/tele/tasmota_2F5D44 --backup-file Config_2f5d44-4281.json

# backup over SSL/TLS, limited to the groups Control, Management and SetOption
decode-config -s mqtts://mqttuser:myBrokerPaszxwo!z@mybroker.example.com --fulltopic tele/tasmota_2F5D44 --backup-file Config_2f5d44-4281.json -g Control Management SetOption

# restore
decode-config -s mqtts://mqttuser:myBrokerPaszxwo!z@mybroker.example.com/tele/tasmota_2F5D44 --restore-file Config_2f5d44-4281.json
```

### Batch processing

Creates one JSON file per device, named by friendly name and Tasmota version:

```bash
# Linux
for device in tasmota1 tasmota2 tasmota3; do ./decode-config -c my.conf -s $device -o Config_@d_@v; done
```

```batch
rem Windows
for %d in (tasmota1 tasmota2 tasmota3) do decode-config -c my.conf -s %d -o Config_@d_@v
```

## File formats

**decode-config** handles three file formats for backup and restore.

### .dmp format

The original Tasmota format, created by the web UI "*Configuration*" / "*Backup Configuration*" and read by "*Restore Configuration*". It is binary and encrypted.

Create it with `--backup-file <filename> --backup-type dmp`.

### .json format

The default format: the complete configuration as human readable, editable plain text in [JSON](http://www.json.org/) notation. It is the only format that allows [partial modification](#restore-a-subset-of-data).

Create it with `--backup-file <filename>` (`--backup-type json` is optional).

> **Note**  
The keys are the variable names of the Tasmota source in [tasmota_types.h](https://github.com/arendst/Tasmota/blob/master/tasmota/include/tasmota_types.h), not the names of the web commands.

### .bin format

Binary with the same structure as `.dmp`, with two differences: it is not encrypted and has 4 additional bytes at the end.

Create it with `--backup-file <filename> --backup-type bin`.

It is only meant for viewing the configuration data in binary form. Editing is hardly possible because a checksum covers the data.

## Program parameter

Every short parameter (`-s`) has a long form (`--source`). Not every long parameter has a short form. `-h` / `--help` prints a short help.

### --full-help

`-H` / `--full-help` prints the full help:

<details>

  ```help
  usage: decode-config.py [-s <filename|host|url>] [-p <password>] [--fulltopic <topic>]
                          [--cafile <file>] [--certfile <file>] [--keyfile <file>]
                          [--insecure] [--keepalive <sec>] [-i <restorefile>]
                          [-o <backupfile>] [-t json|bin|dmp] [-E] [-e] [-F]
                          [--json-indent <indent>] [--json-compact] [--json-show-pw]
                          [--json-header] [--cmnd-indent <indent>] [--cmnd-groups]
                          [--cmnd-sort] [--cmnd-use-rule-concat] [--cmnd-use-backlog]
                          [-c <configfile>] [-S] [-T json|cmnd|command]
                          [-g <groupname> [<groupname> ...]] [-w] [--dry-run] [-h] [-H]
                          [-v] [-V]

  Backup/Restore Tasmota configuration data.

  Source:
    Read/Write Tasmota configuration from/to

    -s, --source <filename|host|url>
                          source used for the Tasmota configuration (default: None), the
                          source parameter is mandatory. Specify source type, path, file,
                          user, password, hostname, port and topic at once as an URL. The
                          URL must be in the form
                          'scheme://[username[:password]@]host[:port][/topic]|pathfile'
                          where 'scheme' is 'file' for a tasmota binary config file,
                          'http' for a Tasmota HTTP web connection and 'mqtt(s)' for
                          Tasmota MQTT transport ('mqtts' uses a TLS connection to MQTT
                          server)
    -p, --password <password>
                          Web server password on HTTP source (set by Tasmota 'WebPassword'
                          command), MQTT server password in MQTT source (set by Tasmota
                          'MqttPassword' command) (default: None)

  MQTT:
    MQTT transport settings

    --fulltopic <topic>   Optional MQTT transport fulltopic used for accessing Tasmota
                          device (default: )
    --cafile <file>       Enables SSL/TLS connection: path to a or filename of the
                          Certificate Authority certificate files that are to be treated
                          as trusted by this client (default None)
    --certfile <file>     Enables SSL/TLS connection: filename of a PEM encoded client
                          certificate file (default None)
    --keyfile <file>      Enables SSL/TLS connection: filename of a PEM encoded client
                          private key file (default None)
    --insecure            suppress verification of the MQTT server hostname in the server
                          certificate (default False)
    --keepalive <sec>     keepalive timeout for the client (default 60)

  Backup/Restore:
    Backup & restore specification

    -i, --restore-file <restorefile>
                          file to restore configuration from (default: None).
                          Replacements: @v=firmware version from config, @d=devicename,
                          @f=friendlyname1, @h=hostname from config, @H=device hostname
                          (http source only), @t=topic
    -o, --backup-file <backupfile>
                          file to backup configuration to, can be specified multiple times
                          (default: None). Replacements: @v=firmware version from config,
                          @d=devicename, @f=friendlyname1, @h=hostname from config,
                          @H=device hostname (http source only), @F=configuration filename
                          from MQTT request (mqtt source only), @t=topic
    -t, --backup-type json|bin|dmp
                          backup filetype (default: 'json')
    -E, --extension       append filetype extension for -i and -o filename (default)
    -e, --no-extension    do not append filetype extension, use -i and -o filename as
                          passed
    -F, --force-restore   force restore even configuration is identical

  JSON output:
    JSON format specification. To revert an option, insert "dont" or "no" after "json",
    e.g. --json-no-indent, --json-dont-show-pw, --json-no-header

    --json-indent <indent>
                          pretty-printed JSON output using indent level (default: 'None').
                          -1 disables indent.
    --json-compact        compact JSON output by eliminate whitespace
    --json-show-pw        unhide passwords (default)
    --json-header         include the key 'header' (information about the program run and
                          the config data) in the JSON output (default)

  Tasmota command output:
    Tasmota command output format specification. To revert an option, insert "dont" or
    "no" after "cmnd", e.g. --cmnd-no-indent, --cmnd-dont-sort

    --cmnd-indent <indent>
                          Tasmota command grouping indent level (default: '2'). 0 disables
                          indent
    --cmnd-groups         group Tasmota commands (default)
    --cmnd-sort           sort Tasmota commands (default)
    --cmnd-use-rule-concat
                          use rule concatenation with + for Tasmota 'Rule' command
    --cmnd-use-backlog    use 'Backlog' for Tasmota commands as much as possible

  Common:
    Optional arguments

    -c, --config <configfile>
                          program config file - can be used to set default command
                          parameters (default: None)
    -S, --output          display output regardsless of backup/restore usage (default do
                          not output on backup or restore usage)
    -T, --output-format json|cmnd|command
                          display output format (default: 'json')
    -g, --group <groupname>
                          limit data processing to command groups ['Control', 'Display',
                          'Domoticz', 'Hdmi', 'Internal', 'Knx', 'Light', 'Management',
                          'Mqtt', 'Power', 'Rf', 'Rules', 'Sensor', 'Serial', 'Setoption',
                          'Settings', 'Shutter', 'System', 'Telegram', 'Timer', 'Usf',
                          'Wifi', 'Zigbee'] (default no filter)
    -w, --ignore-warnings
                          do not exit on warnings. Not recommended, used by your own
                          responsibility!
    --dry-run             test program without changing configuration data on device or
                          file

  Info:
    Extra information

    -h, --help            show usage help message and exit
    -H, --full-help       show full help message and exit
    -v, --verbose         produce more output about what the program does
    -V, --version         show program version (and config version if --source is given)
                          and exit

  The arguments -s <filename|host|url> must be given.

  Args that start with '--' can also be set in a config file (specified via -c). Config
  file syntax allows: key=value, flag=true, stuff=[a,b,c] (for details, see syntax at
  https://goo.gl/R74nmi). In general, command-line values override config file values
  which override defaults.
  ```

> **Note**  
If you miss parameters here that are already in use, don't worry, they are still there.  
For details see [Obsolete parameters](#obsolete-parameters)
</details>

### Obsolete parameters

These parameters still work but are no longer listed in the help.

**Source** - replaced by `-s` / `--source` (use a [URL](https://en.wikipedia.org/wiki/URL)):

* `-f`, `--file`, `--tasmota-file`, `tasmotafile` `<filename>`: Tasmota configuration file
* `-d`, `--device`, `--host` `<host|url>`: hostname, IP address or URL of the device
* `-P`, `--port` `<port>`: TCP/IP port of the host connection (default: 80)
* `-u`, `--username` `<username>`: HTTP username (default: admin)

**JSON formatting**

* `--json-unhide-pw`: same as `--json-show-pw`
* `--json-hide-pw`: same as `--json-dont-show-pw`
* `--json-sort`: sort the JSON output (default)
* `--json-unsort`: do not sort the JSON output

## Generated Tasmota commands

The tables below list the Tasmota commands per group:

* **Supported**: generated by `--output-format cmnd`.
* ***Ad hoc***: commands for immediate actions that do not change settings, so they cannot be generated.
* **`Unsupported`**: not implemented in **decode-config**.

<details>

  | Group              | Supported                           | *Ad hoc*                      | `Unsupported` |
  |--------------------|-------------------------------------|-------------------------------|---------------|
  | **Control**        | BlinkCount                          | *Backlog*                     |               |
  |                    | BlinkTime                           | *Buzzer*                      |               |
  |                    | ButtonDebounce                      | *FanSpeed*                    |               |
  |                    | DevGroupName                        | *LedPower*                    |               |
  |                    | DevGroupShare                       |                               |               |
  |                    | DevGroupTie                         |                               |               |
  |                    | Interlock                           |                               |               |
  |                    | JsonPP                              |                               |               |
  |                    | LedMask                             |                               |               |
  |                    | LedPwmMode<x\>                      |                               |               |
  |                    | LedPwmOn                            |                               |               |
  |                    | LedPwmOff                           |                               |               |
  |                    | LedState                            |                               |               |
  |                    | Power<x\>                           |                               |               |
  |                    | PowerLock<x\>                       |                               |               |
  |                    | PowerOnState                        |                               |               |
  |                    | PulseTime<x\>                       |                               |               |
  |                    | SwitchDebounce                      |                               |               |
  |                    | SwitchMode<x\>                      |                               |               |
  |                    | VRelay                              |                               |               |
  |                    | Webbutton<x\>                       |                               |               |
  |                    | WCAEC<sup>2</sup>                   |                               |               |
  |                    | WCAECDSP<sup>2</sup>                |                               |               |
  |                    | WCAECValue<sup>2</sup>              |                               |               |
  |                    | WCAELevel<sup>2</sup>               |                               |               |
  |                    | WCAGC<sup>2</sup>                   |                               |               |
  |                    | WCAGCGain<sup>2</sup>               |                               |               |
  |                    | WCAWB<sup>2</sup>                   |                               |               |
  |                    | WCAWBGain<sup>2</sup>               |                               |               |
  |                    | WCBPC<sup>2</sup>                   |                               |               |
  |                    | WCBrightness<sup>2</sup>            |                               |               |
  |                    | WCClock<sup>2</sup>                 |                               |               |
  |                    | WCColorbar<sup>2</sup>              |                               |               |
  |                    | WCContrast<sup>2</sup>              |                               |               |
  |                    | WCDCW<sup>2</sup>                   |                               |               |
  |                    | WCFeature<sup>2</sup>               |                               |               |
  |                    | WCFlip<sup>2</sup>                  |                               |               |
  |                    | WCGainCeiling<sup>2</sup>           |                               |               |
  |                    | WCGammaCorrect<sup>2</sup>          |                               |               |
  |                    | WCLensCorrect<sup>2</sup>           |                               |               |
  |                    | WCMirror<sup>2</sup>                |                               |               |
  |                    | WCResolution<sup>2</sup>            |                               |               |
  |                    | WCRtsp<sup>2</sup>                  |                               |               |
  |                    | WCSAuth<sup>2</sup>                 |                               |               |
  |                    | WCSaturation<sup>2</sup>            |                               |               |
  |                    | WCSpecialEffect<sup>2</sup>         |                               |               |
  |                    | WCStream<sup>2</sup>                |                               |               |
  |                    | WCWBMode<sup>2</sup>                |                               |               |
  |                    | WCWPC<sup>2</sup>                   |                               |               |
  | **Management**     | DeepSleepTime                       | *Delay*                       |               |
  |                    | DeviceName                          | *Gpios*                       |               |
  |                    | Emulation                           | *I2Cscan*                     |               |
  |                    | FileLog                             | *Modules*                     |               |
  |                    | FriendlyName<x\>                    | *Reset*                       |               |
  |                    | Gpio<x\>                            | *Restart*                     |               |
  |                    | I2CDriver<x\>                       | *State*                       |               |
  |                    | Ifx                                 | *Status*                      |               |
  |                    | IfxBucket                           | *Upgrade*                     |               |
  |                    | IfxHost                             | *Upload*                      |               |
  |                    | IfxOrg                              | *SSPMLog<sup>2</sup>*         |               |
  |                    | IfxPassword                         | *SSPMEnergy<sup>2</sup>*      |               |
  |                    | IfxPort                             | *SSPMHistory<sup>2</sup>*     |               |
  |                    | IfxToken                            | *SSPMScan<sup>2</sup>*        |               |
  |                    | IfxUser                             | *SSPMIamHere<sup>2</sup>*     |               |
  |                    | IfxRP                               |                               |               |
  |                    | IfxPeriod                           |                               |               |
  |                    | IfxSensor                           |                               |               |
  |                    | L1MusicSync                         |                               |               |
  |                    | Ldo<x\>                             |                               |               |
  |                    | LogHost                             |                               |               |
  |                    | LogPort                             |                               |               |
  |                    | Module                              |                               |               |
  |                    | Module2                             |                               |               |
  |                    | MqttLog                             |                               |               |
  |                    | NtpServer<x\>                       |                               |               |
  |                    | OtaUrl                              |                               |               |
  |                    | Pwm<x\>                             |                               |               |
  |                    | PwmFrequency                        |                               |               |
  |                    | PwmRange                            |                               |               |
  |                    | RtcNtpserver                        |                               |               |
  |                    | SaveData                            |                               |               |
  |                    | SerialLog                           |                               |               |
  |                    | SetSensor<x\>                       |                               |               |
  |                    | Sleep                               |                               |               |
  |                    | SSPMDisplay<sup>2</sup>             |                               |               |
  |                    | Sunrise                             |                               |               |
  |                    | SwitchText<x\>                      |                               |               |
  |                    | SysLog                              |                               |               |
  |                    | Template                            |                               |               |
  |                    | Time                                |                               |               |
  |                    | TimeSTD                             |                               |               |
  |                    | TimeDST                             |                               |               |
  |                    | Timezone                            |                               |               |
  |                    | TouchThres<sup>2</sup>              |                               |               |
  |                    | TuyaMCU                             |                               |               |
  |                    | TuyaTempSetRes                      |                               |               |
  |                    | WebLog                              |                               |               |
  |                    | WebSensor<x\>                       |                               |               |
  |                    | WebTime                             |                               |               |
  | **WiFi**           | AP                                  | *Ping<x\>*                    |               |
  |                    | CORS                                | *WebSend*                     |               |
  |                    | DnsTimeout                          | *Publish*                     |               |
  |                    | Ethernet<sup>2</sup>                | *Publish2*                    |               |
  |                    | EthAddress<sup>2</sup>              |                               |               |
  |                    | EthClockMode<sup>2</sup>            |                               |               |
  |                    | EthType<sup>2</sup>                 |                               |               |
  |                    | EthIPAddress<sup>2</sup>            |                               |               |
  |                    | EthSubnetmask<sup>2</sup>           |                               |               |
  |                    | EthGateway<sup>2</sup>              |                               |               |
  |                    | EthDNSServer<sup>2</sup>            |                               |               |
  |                    | EthDNSServer2<sup>2</sup>           |                               |               |
  |                    | Hostname                            |                               |               |
  |                    | IPAddress<x\>                       |                               |               |
  |                    | Password<x\>                        |                               |               |
  |                    | RgxAddress                          |                               |               |
  |                    | RgxEthernet                         |                               |               |
  |                    | RgxNAPT                             |                               |               |
  |                    | RgxPassword                         |                               |               |
  |                    | RgxSsid                             |                               |               |
  |                    | RgxState                            |                               |               |
  |                    | RgxSubnet                           |                               |               |
  |                    | Ssid<x\>                            |                               |               |
  |                    | WebPassword                         |                               |               |
  |                    | WebCanvas                           |                               |               |
  |                    | WebColor<x\>                        |                               |               |
  |                    | WebRefresh                          |                               |               |
  |                    | WebServer                           |                               |               |
  |                    | Wifi                                |                               |               |
  |                    | WifiConfig                          |                               |               |
  |                    | WifiPower                           |                               |               |
  | **MQTT**           | ButtonRetain                        | *Subscribe*                   |               |
  |                    | ButtonTopic                         | *Unsubscribe*                 |               |
  |                    | FullTopic                           |                               |               |
  |                    | GroupTopic<x\>                      |                               |               |
  |                    | InfoRetain                          |                               |               |
  |                    | MqttClient                          |                               |               |
  |                    | MqttFingerprint                     |                               |               |
  |                    | MqttHost                            |                               |               |
  |                    | MqttKeepAlive                       |                               |               |
  |                    | MqttPassword                        |                               |               |
  |                    | MqttPort                            |                               |               |
  |                    | MqttRetry                           |                               |               |
  |                    | MqttUser                            |                               |               |
  |                    | MqttTimeout                         |                               |               |
  |                    | MqttWifiTimeout                     |                               |               |
  |                    | PowerRetain                         |                               |               |
  |                    | Prefix<x\>                          |                               |               |
  |                    | SensorRetain                        |                               |               |
  |                    | StateRetain                         |                               |               |
  |                    | StateText<x\>                       |                               |               |
  |                    | StatusRetain                        |                               |               |
  |                    | SwitchRetain                        |                               |               |
  |                    | SwitchTopic                         |                               |               |
  |                    | TelePeriod                          |                               |               |
  |                    | Topic                               |                               |               |
  | **Rules**          | CalcRes                             | *Add<x\>*                     |               |
  |                    | Mem<x\>                             | *Event*                       |               |
  |                    | Rule<x\>                            | *Mult<x\>*                    |               |
  |                    | Script                              | *RuleTimer<x\>*               |               |
  |                    |                                     | *Scale<x\>*                   |               |
  |                    |                                     | *Sub<x\>*                     |               |
  |                    |                                     | *Var<x\>*                     |               |
  | **Telegram**       | TmState                             |                               |               |
  | **Timer**          | Latitude                            |                               |               |
  |                    | Longitude                           |                               |               |
  |                    | Timers                              |                               |               |
  |                    | Timer<x\>                           |                               |               |
  | **Sensor**         | Adc                                 | *Bh1750MTime<x\>*             |               |
  |                    | AdcParam                            | *GlobalHum*                   |               |
  |                    | Altitude                            | *GlobalTemp*                  |               |
  |                    | AmpRes                              | *Sensor27*                    |               |
  |                    | AS3935AutoNF                        | *Sensor50*                    |               |
  |                    | AS3935AutoDisturber                 | *Sensor52*                    |               |
  |                    | AS3935AutoNFMax                     | *Sensor53*                    |               |
  |                    | AS3935MQTTEvent                     | *Sensor60<sup>1</sup>*        |               |
  |                    | AS3935NFTime                        | *Sensor34 1,Sensor34 2*       |               |
  |                    | AS3935NoIrqEvent                    |                               |               |
  |                    | AS3935DistTime                      |                               |               |
  |                    | AS3935SetMinStage                   |                               |               |
  |                    | Bh1750Resolution<x\>                |                               |               |
  |                    | Counter<x\>                         |                               |               |
  |                    | CounterDebounce                     |                               |               |
  |                    | CounterDebounceLow                  |                               |               |
  |                    | CounterDebounceHigh                 |                               |               |
  |                    | CounterType<x\>                     |                               |               |
  |                    | EnergyRes                           |                               |               |
  |                    | HotPlug                             |                               |               |
  |                    | HumOffset                           |                               |               |
  |                    | HumRes                              |                               |               |
  |                    | NPCLRes                             |                               |               |
  |                    | NPIONRes                            |                               |               |
  |                    | NPPHRes                             |                               |               |
  |                    | NPResult                            |                               |               |
  |                    | NPSetOption<x\>                     |                               |               |
  |                    | NPTelePeriod                        |                               |               |
  |                    | PressRes                            |                               |               |
  |                    | OT_Flags                            |                               |               |
  |                    | OT_Save_Setpoints                   |                               |               |
  |                    | OT_TBoiler                          |                               |               |
  |                    | OT_TWater                           |                               |               |
  |                    | Sensor10                            |                               |               |
  |                    | Sensor114                           |                               |               |
  |                    | Sensor116                           |                               |               |
  |                    | Sensor13                            |                               |               |
  |                    | Sensor15                            |                               |               |
  |                    | Sensor18                            |                               |               |
  |                    | Sensor20                            |                               |               |
  |                    | Sensor29                            |                               |               |
  |                    | Sensor34                            |                               |               |
  |                    | Sensor40                            |                               |               |
  |                    | Sensor68                            |                               |               |
  |                    | Sensor96                            |                               |               |
  |                    | Shift595DeviceCount                 |                               |               |
  |                    | SpeedUnit                           |                               |               |
  |                    | TempRes                             |                               |               |
  |                    | TempOffset                          |                               |               |
  |                    | VoltRes                             |                               |               |
  |                    | WattRes                             |                               |               |
  |                    | WeightRes                           |                               |               |
  |                    | Wiper<x\>                           |                               |               |
  | **Power**          | CurrentCal                          | *ModuleAddress*               |               |
  |                    | CurrentHigh                         | *Status8*                     |               |
  |                    | CurrentLow                          | *Status9*                     |               |
  |                    | CurrentSet<x\>                      |                               |               |
  |                    | EnergyCols                          |                               |               |
  |                    | EnergyDisplay                       |                               |               |
  |                    | EnergyExport                        |                               |               |
  |                    | EnergyExportActive                  |                               |               |
  |                    | EnergyToday                         |                               |               |
  |                    | EnergyTotal                         |                               |               |
  |                    | EnergyUsage                         |                               |               |
  |                    | EnergyYesterday                     |                               |               |
  |                    | FreqRes                             |                               |               |
  |                    | FrequencyCal                        |                               |               |
  |                    | FrequencySet                        |                               |               |
  |                    | MaxEnergy                           |                               |               |
  |                    | MaxEnergyStart                      |                               |               |
  |                    | MaxPower                            |                               |               |
  |                    | MaxPowerHold                        |                               |               |
  |                    | MaxPowerWindow                      |                               |               |
  |                    | PowerCal                            |                               |               |
  |                    | PowerDelta                          |                               |               |
  |                    | PowerHigh                           |                               |               |
  |                    | PowerLow                            |                               |               |
  |                    | PowerSet<x\>                        |                               |               |
  |                    | Sensor54                            |                               |               |
  |                    | SSPMDisplay<sup>2</sup>             |                               |               |
  |                    | SSPMDump<sup>2</sup>                |                               |               |
  |                    | SSPMEnergyTotal<x\><sup>2</sup>     |                               |               |
  |                    | SSPMEnergyYesterday<x\><sup>2</sup> |                               |               |
  |                    | Tariff<x\>                          |                               |               |
  |                    | VoltageCal                          |                               |               |
  |                    | VoltageHigh                         |                               |               |
  |                    | VoltageLow                          |                               |               |
  |                    | VoltageSet<x\>                      |                               |               |
  | **Usf**            | UfsFTP                              |                               | `UfsType`     |
  |                    |                                     |                               | `UfsSize`     |
  |                    |                                     |                               | `UfsFree`     |
  |                    |                                     |                               | `UfsDelete`   |
  |                    |                                     |                               | `UfsRename`   |
  |                    |                                     |                               | `UfsRun`      |
  |                    |                                     |                               | `UfsServe`    |
  | **Light**          | BriMin                              | *Dali\**                      | `Color<x>`    |
  |                    | BriPreset                           | *Channel<x\>*                 | `Dimmer`      |
  |                    | DaliGroupSliders                    | *CT*                          |               |
  |                    | DaliLight                           | *CTRange*                     |               |
  |                    | DaliNoBS                            | *HsbColor*                    |               |
  |                    | DaliWeb                             | *Led<x\>*                     |               |
  |                    | DimmerRange                         | *Palette*                     |               |
  |                    | DimmerStep                          | *White*                       |               |
  |                    | Fade                                | *VirtualCT*                   |               |
  |                    | LedTable                            |                               |               |
  |                    | Pixels                              |                               |               |
  |                    | PixelType                           |                               |               |
  |                    | PWMDimmerPWMs                       |                               |               |
  |                    | RGBWWTable                          |                               |               |
  |                    | Rotation                            |                               |               |
  |                    | Scheme                              |                               |               |
  |                    | ShdLeadingEdge                      |                               |               |
  |                    | ShdWarmupBrightness                 |                               |               |
  |                    | ShdWarmupTime                       |                               |               |
  |                    | Speed                               |                               |               |
  |                    | StepPixels                          |                               |               |
  |                    | Wakeup                              |                               |               |
  |                    | WakeupDuration                      |                               |               |
  |                    | Width                               |                               |               |
  |                    | ZCDimmerSet                         |                               |               |
  | **RF**             | RfProtocol                          | *RfRaw*                       | `RfCode`      |
  |                    | RfTimeOut                           |                               | `RfHigh`      |
  |                    |                                     |                               | `RfHost`      |
  |                    |                                     |                               | `RfKey<x>`    |
  |                    |                                     |                               | `RfLow`       |
  |                    |                                     |                               | `RfSync`      |
  | **IR**             |                                     | *IRsend<x\>*                  |               |
  |                    |                                     | *IRhvac*                      |               |
  | **SetOption**      | SetOption<x\>                       |                               |               |
  | **Serial**         | Baudrate                            | *SerialSend<x\>*              |               |
  |                    | HVACModbus                          | *SSerialSend<x\><sup>4</sup>* |               |
  |                    | ModbusBaudrate                      | *TCPStart*                    |               |
  |                    | ModbusSerialConfig                  | *TuyaSend<x\>*                |               |
  |                    | SBaudrate                           |                               |               |
  |                    | SerialConfig                        |                               |               |
  |                    | SerialDelimiter                     |                               |               |
  |                    | SSerialConfig                       |                               |               |
  |                    | SSerialMode                         |                               |               |
  |                    | SSerialSend9                        |                               |               |
  |                    | TCPBaudrate                         |                               |               |
  |                    | TCPConfig                           |                               |               |
  | **Domoticz**       | DomoticzIdx<x\>                     |                               |               |
  |                    | DomoticzKeyIdx<x\>                  |                               |               |
  |                    | DomoticzSensorIdx<x\>               |                               |               |
  |                    | DomoticzSwitchIdx<x\>               |                               |               |
  |                    | DomoticzUpdateTimer                 |                               |               |
  | **KNX**            | KNX_ENABLED                         | *KnxTx_Cmnd<x\>*              | `KNX_PA`      |
  |                    | KNX_ENHANCED                        | *KnxTx_Val<x\>*               | `KNX_GA<x>`   |
  |                    |                                     |                               | `KNX_CB<x>`   |
  | **Display**        | DisplayAddress                      | *Display*                     |               |
  |                    | DisplayDimmer                       | *DisplayText*                 |               |
  |                    | DisplayILIMode                      |                               |               |
  |                    | DisplayInvert                       |                               |               |
  |                    | DisplayMode                         |                               |               |
  |                    | DisplayModel                        |                               |               |
  |                    | DisplayRefresh                      |                               |               |
  |                    | DisplaySize                         |                               |               |
  |                    | DisplayType                         |                               |               |
  |                    | DisplayRotate                       |                               |               |
  |                    | DisplayCols                         |                               |               |
  |                    | DisplayRows                         |                               |               |
  |                    | DisplayFont                         |                               |               |
  |                    | DisplayWidth                        |                               |               |
  |                    | DisplayHeight                       |                               |               |
  |                    | DspLine<x\>                         |                               |               |
  |                    | DspSpeed                            |                               |               |
  | **Shutter**        | KeeloqSet                           | *ShutterClose<x\>*            |               |
  |                    | ShutterButton<x\>                   | *ShutterOpen<x\>*             |               |
  |                    | ShutterCalibration<x\>              | *ShutterSetClose<x\>*         |               |
  |                    | ShutterCloseDuration<x\>            | *ShutterStop<x\>*             |               |
  |                    | ShutterCloseEndStopTime<x\>         | *ShutterStopClose<x\>*        |               |
  |                    | ShutterEnableEndStopTime<x\>        | *ShutterStopOpen<x\>*         |               |
  |                    | ShutterFrequency<x\>                | *ShutterStopPosition<x\>*     |               |
  |                    | ShutterInvert<x\>                   | *ShutterStopToggle<x\>*       |               |
  |                    | ShutterInvertWebButtons<x\>         | *ShutterStopToggleDir<x\>*    |               |
  |                    | ShutterLock<x\>                     | *ShutterToggle<x\>*           |               |
  |                    | ShutterMode<x\>                     | *ShutterToggleDir<x\>*        |               |
  |                    | ShutterMotorDelay<x\>               |                               |               |
  |                    | ShutterMotorStop                    |                               |               |
  |                    | ShutterOpenDuration<x\>             |                               |               |
  |                    | ShutterOpenEndStopTime<x\>          |                               |               |
  |                    | ShutterPosition<x\>                 |                               |               |
  |                    | ShutterPWMRange<x\>                 |                               |               |
  |                    | ShutterRelay<x\>                    |                               |               |
  |                    | ShutterSetHalfway<x\>               |                               |               |
  |                    | ShutterSetPosition<x\>              |                               |               |
  |                    | ShutterStopRelay<x\>                |                               |               |
  |                    | ShutterTiltConfig<x\>               |                               |               |
  | **Telegram**       | TmChatId                            | *TmPoll*                      |               |
  |                    | TmFingerprint                       | *TmSend*                      |               |
  |                    | TmState                             |                               |               |
  |                    | TmToken                             |                               |               |
  | **Zigbee**         | BatteryPercentage                   | *ZbBind*                      |               |
  |                    | ZbConfig                            | *ZbForget*                    |               |
  |                    |                                     | *ZbLight*                     |               |
  |                    |                                     | *ZbName*                      |               |
  |                    |                                     | *ZbPermitJoin*                |               |
  |                    |                                     | *ZbPing*                      |               |
  |                    |                                     | *ZbSend*                      |               |
  |                    |                                     | *ZbStatus<x\>*                |               |
  |                    |                                     | *ZbUnbind*                    |               |
  | **Bluetooth**      |                                     | *- all -*                     |               |
  | **Stepper Motors** |                                     | *- all -*                     |               |
  | **MP3 Player**     |                                     | *- all -*                     |               |
  | **Hdmi**           | HdmiAddr                            |                               |               |
  |                    | HdmiType                            |                               |               |

  **Notes**

  1. `Sensor60 13` sets the latitude/longitude; use the commands `Latitude` and `Longitude` instead.
  2. ESP32 only.
  3. Not listed above: for older Tasmota versions the historic command names are generated instead of the current ones, e.g. `Address<x>`, `Cols`, `Dimmer`, `Font`, `Mode`, `Model`, `Refresh`, `Rotate`, `Rows`, `Size` (Display), `DzIdx<x>`, `DzKeyIdx<x>`, `DzSensorIdx<x>`, `DzSwitchIdx<x>`, `DzUpdateTimer` (Domoticz), `EnergyReset<x>`, `SavePower`, `SavePowerHold`, `SavePowerWindow` (Power).
  4. Only `SSerialSend9` is generated; all other `SSerialSend<x>` are ad hoc.
</details>

## Program return codes

**decode-config** returns the following codes:

| Code | Meaning | Description |
|-----:|:--------|:------------|
| 0 | successful | The process finished successfully |
| 1 | restore skipped | Unchanged data, restore not executed |
| 2 | program argument error | Wrong program parameter used (data source missing) |
| 3 | file not found | |
| 4 | data size mismatch | The data size read from the source does not match the expected size |
| 5 | data CRC error | The read data contains a wrong CRC |
| 6 | unsupported configuration version | The source data is from an unsupported (Sonoff-)Tasmota version |
| 7 | configuration file read error | Error while reading the configuration source file |
| 8 | JSON file decoding error | Error within the read JSON file |
| 9 | restore file data error | Error while writing the new binary data |
| 10 | device data download error | Configuration data could not be downloaded from the device (web server missing or disabled) |
| 11 | device data upload error | Configuration data could not be uploaded to the device (web server missing or disabled, connection lost, ...) |
| 12 | invalid configuration data | The source contains invalid basic data (wrong platform id, ...) |
| 20 | python module missing | A necessary Python library module is missing |
| 21 | internal error | An unexpected internal error occurred |
| 22 | HTTP connection error | The HTTP connection to the source device was lost or is unavailable |
| 23 | MQTT connection error | MQTT server connection error |
| 24... | python library exit code | An unexpected internal library error occurred |
| 4xx / 5xx | HTTP errors | |
