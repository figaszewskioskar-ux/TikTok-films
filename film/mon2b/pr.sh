#!/bin/bash
# pr.sh PW U ujęcia…: próbne kadry, jedno po drugim w tle
PW=$1 U=$2 SP=2 TR=1 SZYBKO=1 setsid nohup nice -n -0 /opt/bl/v/bin/python kadry.py probne "${@:3}" >logi/pr_$3.log 2>&1 &
