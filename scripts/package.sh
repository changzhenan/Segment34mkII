#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
: "${CIQ_DEV_KEY:?Set CIQ_DEV_KEY to the developer key outside the repository}"
mkdir -p bin
for device in fr255 fr255m; do
    monkeyc -f monkey.jungle -d "$device" -y "$CIQ_DEV_KEY" -l 2 -r -o "bin/Crisp34-$device.prg"
    monkeyc -f monkey.jungle -d "$device" -y "$CIQ_DEV_KEY" -l 2 -t -o "bin/Crisp34-$device-test.prg"
done
# The IQ archive includes debug source paths even with -r. Export from a
# temporary source tree so the signed package never includes the home path.
stage=$(mktemp -d /tmp/crisp34.XXXXXXXX)
trap 'rm -rf "$stage"' EXIT
cp -R manifest.xml monkey.jungle source resources resources-* disp-resources "$stage/"
key=$(cd "$(dirname "$CIQ_DEV_KEY")" && pwd)/$(basename "$CIQ_DEV_KEY")
(
    cd "$stage"
    mkdir bin
    monkeyc -f monkey.jungle -y "$key" -l 2 -r -e -o bin/Crisp34-MIP.iq
)
cp "$stage/bin/Crisp34-MIP.iq" bin/Crisp34-MIP.iq
cp LICENSE bin/LICENSE
