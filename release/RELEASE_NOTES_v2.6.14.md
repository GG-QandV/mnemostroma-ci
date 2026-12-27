# Release Notes — Mnemostroma v2.6.14

> **Date:** 2026-12-27

Mnemostroma can be installed on Fedora and the RHEL family with the documented commands.

## What was wrong

- The README promised Fedora but gave only commands for `apt`.
- The system Python of Fedora 45 (3.15) is too new and the one of RHEL 9 (3.9) is too old, so the installer
  stopped without saying what to do.
- Without git the installation failed with an error of `pip`.

## Now

On Fedora, RHEL, AlmaLinux and Rocky Linux (9 or 10) run this first:

```bash
sudo dnf install -y git-core python3.14
```

Then the usual command for Linux:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/GG-QandV/mnemostroma/main/scripts/install-daemon.sh)
```

If git or a supported Python is missing, the installer names the command that installs it. The hint about the
system libraries of the tray icon names the packages for `dnf` too.

## Update

If Mnemostroma already runs, you do not need this version: the memory, the services and the database format
are the same as in 2.6.13. To update, follow `UPGRADE.md`.

## Tests

The published commands were run on Fedora 45, AlmaLinux 10 and AlmaLinux 9 in containers with systemd, and on
temporary machines with Ubuntu 24.04, Windows Server 2025, Windows 11 (ARM), macOS 15 on Apple Silicon and
Intel. The checks are public: https://github.com/GG-QandV/mnemostroma-ci

**Not tested:** SELinux in enforcing mode, the tray icon on a Fedora desktop, RHEL and Rocky Linux themselves
(AlmaLinux is built to be compatible with them), Windows 10, start after a real reboot.
