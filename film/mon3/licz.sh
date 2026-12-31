#!/bin/bash
# licz.sh procesy ujęcia…  (zmienne: SZ szerokość, PR próbki, KROK co ile klatek, TR wątki, KL katalog)
cd "$(dirname "$0")"; P=/opt/bl/v/bin/python; n=$1; shift; printf '%s\n' "$@" | xargs -P $n -n 1 sh -c "$P kadry.py film \$0 2>&1 | grep --line-buffered -E '^[RSP][0-9]|Error|line .* in _|line .* in a'"; echo KONIEC
