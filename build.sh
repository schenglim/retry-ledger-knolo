#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
P="$PWD"; H="$P/.sandbox-home"
mkdir -p "$H" "$P/managed" "$P/evidence"
env -i PATH="$PATH" HOME="$H" node node_modules/@knolo/box/bin/knolo-box.mjs init --force --config "$H/box.config.json" --skills "$P/skills" --managed-skills "$P/managed" --agent publisher
env -i PATH="$PATH" HOME="$H" node node_modules/@knolo/box/bin/knolo-box.mjs build --config "$H/box.config.json"
cp "$H/.knolo/box/skills.v5" evidence/skills.v5
cp "$H/.knolo/box/pins.json" evidence/pins.json
cp "$H/.knolo/box/policy.json" evidence/policy.json
env -i PATH="$PATH" HOME="$H" node node_modules/@knolo/cli/bin/knolo.mjs verify evidence/skills.v5 > evidence/pack.verify.json
