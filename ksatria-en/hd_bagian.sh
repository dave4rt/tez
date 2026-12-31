#!/bin/bash
# hd_bagian.sh <folder> <part ...>: HD pictures of several entry files into one folder. finished pictures are skipped, so the same line can be started again
cd "$(dirname "$0")"; D=$1; shift; for b in "$@"; do ENTRY=${b%%:*}.ts ./hd.sh $D ${b##*:} | tail -1; done
