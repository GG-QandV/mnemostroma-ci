# System Assessment — Mnemostroma v2.6.12

**Date:** 2026-12-26
**Source:** public runs of https://github.com/GG-QandV/mnemostroma-ci on the code of this release, and an
isolated daemon with fresh libraries on Linux.

| Check | Windows Server 2025 | macOS 15, Apple Silicon | Linux |
|---|---|---|---|
| Installation from scratch | passed, Python 3.13 | passed, Python 3.13 | package with fresh libraries, Python 3.12 |
| Autostart registered, processes run | passed | passed | not repeated |
| Write, search by meaning, 12 MCP tools | passed | passed | passed |
| Notes kept after stop and start | passed | passed | passed |

## Watch items

- The first start needs about 340 MB of models from the network.
- On Windows the services run in console windows of the signed-in user.
- Libraries are limited only where a break is known. A new major version of another one can break a new
  installation again; the public checks show it.

## Not covered

Windows 10 and 11, Intel Macs, start after a real reboot, updating an existing installation on Windows and
macOS, the tray as a user sees it, tunnels and the browser extension there.
