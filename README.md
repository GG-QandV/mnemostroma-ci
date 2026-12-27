# Mnemostroma install checks

Manual checks that install [Mnemostroma](https://github.com/GG-QandV/mnemostroma)
from scratch on Windows, macOS and Linux exactly as its documentation says: the commands are
taken from the README, the installers are the published files.

Run: Actions → install → Run workflow. A red step is a finding.

- **System:** Windows Server 2025, Windows 11 (ARM), macOS on Apple Silicon and Intel, Ubuntu.
  Fedora, AlmaLinux 10 and 9 (the same as RHEL) run in a container with systemd: the packages, the
  installation and the services are checked, SELinux and the desktop are not.
- **Source** `release` is what users get from the main repository. `candidate` is the branch
  `candidate` of this repository: the next version, for tests only. Do not install it. For a
  candidate the address of the main repository is redirected on the test machine.
- **Start** `clean` or from an installed older version.

The machines are temporary. No secrets, no tunnels, no personal data.
