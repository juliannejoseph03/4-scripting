#!/usr/bin/env bash
# hello.sh - Prints a greeting with the current timezone-aware date/time
# Usage: ./hello.sh <name>

set -euo pipefail

if [ "$#" -lt 1 ] || [ -z "${1:-}" ]; then
    echo "Usage: $0 <name>" >&2
    exit 1
fi

NAME="$1"
CURRENT_TIME=$(date "+%Y-%m-%d %H:%M:%S %Z (%z)")
echo "Hello ${NAME}, right now the time is ${CURRENT_TIME}"
