#!/bin/sh
# Claude Code sends the event as JSON on stdin.
file=$(python3 -c 'import json,sys; print(json.load(sys.stdin)["tool_input"].get("file_path",""))')
case "$file" in
  *.js|*.ts|*.tsx) npx prettier --write "$file" ;;
esac
exit 0
