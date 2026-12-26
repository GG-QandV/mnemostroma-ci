# Release Notes — Mnemostroma v2.6.12

> **Date:** 2026-12-26

Installation works again. If you installed Mnemostroma since 15 December 2026, or use Windows or macOS,
please update.

## All systems

- **Search by meaning failed in new installations.** They got `tokenizers` 1.0, which Mnemostroma does
  not support. Its version is now limited. Older installations were not affected.
- Python 3.12, 3.13 and 3.14 are supported. On 3.15 the installation stops with a clear message.
- The `pip` and `pipx` commands in the README are corrected.
- `mnemostroma on` right after a stop no longer says "already running" about a daemon that is ending.

## Windows

- The installer finds a supported Python and no longer says "Done" after a failure.
- The daemon, the proxy and the watchdog start, and start again at login.
- `mnemostroma off` lets the daemon save its queue before it stops.

## macOS

- `mnemostroma service install` registers the autostart. Before, the daemon did not start at login.

## Update

Follow `UPGRADE.md`. The database format does not change.

## Tests

Installation from scratch, autostart registration, writing, search, MCP, stop and start were checked on
temporary machines with Windows Server 2025 and macOS 15 (Apple Silicon), and with fresh libraries on Linux.
The checks are public: https://github.com/GG-QandV/mnemostroma-ci

**Not tested:** Windows 10 and 11, Intel Macs, start after a real reboot, updating an existing
installation on Windows and macOS, the tray as a user sees it, tunnels and the browser extension there.
