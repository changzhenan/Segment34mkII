#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
: "${CIQ_DEV_KEY:?Set CIQ_DEV_KEY to the developer key outside the repository}"
mkdir -p bin
for device in fr255 fr255m; do
    monkeyc -f monkey.jungle -d "$device" -y "$CIQ_DEV_KEY" -l 2 -r -o "bin/Crisp34-$device.prg"
    monkeyc -f monkey.jungle -d "$device" -y "$CIQ_DEV_KEY" -l 2 -t -o "bin/Crisp34-$device-test.prg"
done
monkeyc -f monkey.jungle -y "$CIQ_DEV_KEY" -l 2 -r -e -o bin/Crisp34-MIP.iq
cp LICENSE bin/LICENSE
