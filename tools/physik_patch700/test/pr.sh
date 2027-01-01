#!/bin/bash
# bash pr.sh AUFGABEN-RX KURZ,KURZ : bauen, dann Aufgaben, Handy (375) und Beamer gleichzeitig prüfen; Bilder in /tmp/pu
PAR=$(( $(nproc)>=8 ? 4 : 2 )); cd /home/user/lumo && bash tools/physik_patch700/bau.sh | grep -v "ok$"; cd tools/physik_patch700/test
(node te.js "$1" > /tmp/pu/te.txt 2>&1)& i=0
for k in ${2//,/ }; do (node pu.js schritte $k 375 > /tmp/pu/h_$k.txt 2>&1)& (node pu.js schritte $k 1366 praes > /tmp/pu/b_$k.txt 2>&1)& i=$((i+1)); [ $((i%PAR)) = 0 ] && wait; done; wait
grep -v "ok$\|^Aufgaben\|keine Fehler" /tmp/pu/te.txt | head -20; for k in ${2//,/ }; do cat /tmp/pu/h_$k.txt /tmp/pu/b_$k.txt; done
