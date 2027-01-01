#!/bin/sh
# Fire one ECC hook by hand, the way Claude Code would: JSON in, exit code out.
#
#   exercises/0003_fire.sh config edit-eslint-config
#   ECC_HOOK_PROFILE=minimal exercises/0003_fire.sh config edit-eslint-config
set -eu
here=$(cd "$(dirname "$0")" && pwd)

case "$1" in
  config)    args="pre:config-protection scripts/hooks/config-protection.js standard,strict" ;;
  gateguard) args="pre:edit-write:gateguard-fact-force scripts/hooks/gateguard-fact-force.js standard,strict" ;;
  observe)   args="pre:observe scripts/hooks/observe-runner.js standard,strict" ;;
  bash)      args="" ;;   # ECC runs its Bash checks from one dispatcher
  *) echo "hooks: config, gateguard, observe, bash" >&2; exit 64 ;;
esac
runner=${args:+run-with-flags.js}

set +e
"$here/sandbox.sh" env ECC_HOOK_PROFILE="${ECC_HOOK_PROFILE:-standard}" \
  sh -c "CLAUDE_PLUGIN_ROOT=\$ECC node \$ECC/scripts/hooks/${runner:-pre-bash-dispatcher.js} $args" \
  < "$here/0003_payloads/$2.json"
echo "
exit code: $?"
