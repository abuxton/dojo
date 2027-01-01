#!/bin/sh
# Run a command against ECC 2.2.3 without touching your real setup.
#
#   exercises/sandbox.sh ecc --help
#   exercises/sandbox.sh claude -p /context
#
# The command runs in ecc/tmp/project (a scratch git repo), and its home folder
# is ecc/tmp/home, so "~/.claude" means the scratch one. `env -i` drops your
# environment variables, including any API keys.
# The first run downloads the package from npm into ecc/tmp/npm (about 60 MB).
# This protects your settings from mistakes. It is not a security boundary.
set -eu

course=$(cd "$(dirname "$0")/.." && pwd)
lab="$course/tmp"
ecc="$lab/npm/node_modules/ecc-universal"

mkdir -p "$lab/home" "$lab/project" "$lab/npm"
[ -d "$lab/project/.git" ] || git init -q "$lab/project"
[ -d "$ecc" ] || npm install --prefix "$lab/npm" --ignore-scripts --no-audit --no-fund ecc-universal@2.2.3 >&2

cd "$lab/project"
exec env -i HOME="$lab/home" TERM="${TERM:-dumb}" \
  PATH="$lab/npm/node_modules/.bin:$PATH" \
  ECC="$ecc" COURSE="$course" "$@"
