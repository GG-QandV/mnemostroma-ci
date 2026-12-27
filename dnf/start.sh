#!/bin/bash
# Usage: start.sh fedora|almalinux-10|almalinux-9. Starts the system in a container without extra privileges.
set -eu
case $1 in
  fedora) base=fedora:latest ;;
  almalinux-10) base=almalinux:10 ;;
  almalinux-9) base=almalinux:9 ;;
  *) echo "unknown system: $1"; exit 1 ;;
esac
docker build -q -f dnf/Containerfile --build-arg BASE=$base --build-arg UID="$(id -u)" -t mnemo-dnf dnf
docker run -d --name mnemo-dnf --memory 4g --cgroupns private --security-opt writable-cgroups=true \
  --tmpfs /run --tmpfs /tmp -e container=docker \
  -v "$GITHUB_WORKSPACE:$GITHUB_WORKSPACE" -v "$RUNNER_TEMP:$RUNNER_TEMP" mnemo-dnf
for _ in $(seq 30); do
  docker exec mnemo-dnf systemctl is-active -q systemd-logind && exit 0
  sleep 1
done
docker exec mnemo-dnf systemctl --no-pager --failed; exit 1
