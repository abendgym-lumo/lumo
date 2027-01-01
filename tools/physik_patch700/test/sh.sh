#!/bin/bash
# bash sh.sh NAME… : Animationen fotografieren und zu einem Blatt zusammenfügen (/tmp/pu/x.png). NAME@f,f;f = Reglerstellungen 0…1
cd "$(dirname "$0")"; node pu.js anim "$@"; L=(); for n in "$@"; do m=${n%%%*}; L+=("/tmp/pu/a_${m%%@*}.png"); done; python3 zus.py /tmp/pu/x.png 1480 "${L[@]}"
