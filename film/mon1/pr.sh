#!/bin/bash
# szybkie próbne kadry: pr.sh ujęcia…  (U=ułamki)
/opt/bl/v/bin/python kadry.py probne "$@" 2>&1 | grep --line-buffered -E "budowa|Error|line .* in"
