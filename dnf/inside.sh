#!/bin/bash
# Runs a step of the workflow as the user of the container. Usage: inside.sh <script>
exec docker exec -u ci -w "$PWD" -e USER=ci -e GITHUB_ENV -e GITHUB_WORKSPACE -e PYTHONIOENCODING \
  -e RAW -e PY -e XDG_RUNTIME_DIR -e DBUS_SESSION_BUS_ADDRESS \
  mnemo-dnf bash --noprofile --norc -eo pipefail "$1"
