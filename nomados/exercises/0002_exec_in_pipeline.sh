#!/usr/bin/env bash
# Lesson 0002: does `exec` inside a pipeline replace the script's shell?
# entrypoint.sh ends with `exec nomad agent ... 2>&1 | tee ...`. This runs the
# same shape with `echo` in place of Nomad. If exec replaced this shell, the
# last line would never print.
echo "script shell PID: $$"
exec echo "  from exec, inside the pipeline" 2>&1 | cat
echo "this line ran, so exec replaced only the pipeline's subshell, not PID $$"
