# System Assessment — Mnemostroma v2.6.14

**Date:** 2026-12-27
**Source:** public runs of https://github.com/GG-QandV/mnemostroma-ci on the code of this release.

## Linux

| Check | Ubuntu 24.04 | Fedora 45 | AlmaLinux 10 | AlmaLinux 9 |
|---|---|---|---|---|
| Installation with the published commands | passed | passed | passed | passed |
| Services run under systemd and are enabled | passed | passed | passed | passed |
| Write, search by meaning, 12 MCP tools | passed | passed | passed | passed |
| Everything stops with `off`; notes kept after `on` | passed | passed | passed | passed |
| A daily copy of the database is made, the last two are kept | passed | passed | passed | passed |
| Update from 2.6.13 | passed | passed | passed | not run |

Fedora and AlmaLinux run in containers with systemd.

## Windows and macOS

| Check | Windows Server 2025 | Windows 11, ARM | macOS 15, Apple Silicon | macOS 15, Intel |
|---|---|---|---|---|
| Installation with the published files and commands | passed | passed | passed | passed |
| Autostart registered, services run | passed | passed | passed | passed |
| Write, search by meaning, 12 MCP tools | passed | passed | passed | passed |
| Everything stops with `off`; notes kept after `on` | passed | passed | passed | passed |
| A daily copy of the database is made, the last two are kept | passed | passed | passed | passed |
| Update from 2.6.13 | passed | not run | passed | not run |
| Removal | passed | passed | passed | passed |

## Watch items

- Python 3.15 is not supported until `onnxruntime` publishes packages for it.
- GNOME shows the tray icon only with the extension `gnome-shell-extension-appindicator`.

## Not covered

SELinux in enforcing mode, the tray icon on a Fedora desktop, RHEL and Rocky Linux themselves, Windows 10,
start after a real reboot, tunnels and the browser extension on Windows and macOS.
