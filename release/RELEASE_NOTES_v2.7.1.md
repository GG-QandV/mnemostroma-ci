# Release Notes — Mnemostroma v2.7.1

> **Date:** 2027-01-02

**The daemon takes less memory when nobody is writing.**

The model that recognises names, technologies and dates leaves the memory after ten minutes without new messages and comes
back with the next one. On a working Linux daemon the memory went from 664 to 367 MB. The first message after a pause takes
about a second longer; search is not affected.

`resources.ner_idle_unload_min` in `config.json` sets the minutes, 0 keeps the model loaded.

**Fixed:** on Windows the removal left the task "Mnemostroma Direct" in the Task Scheduler.

**Update:** follow `UPGRADE.md`. Nothing to change in the settings.
