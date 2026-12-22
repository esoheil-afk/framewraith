#!/usr/bin/env bash
# Fast checks that need no image build.
set -euo pipefail
cd "$(dirname "$0")/.."
shellcheck build_files/*.sh installer/*.sh tests/run.sh system_files/usr/libexec/switchkit/*
python3 -m unittest discover -s tests -v
