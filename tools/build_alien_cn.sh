#!/bin/bash
set -e
cd AlienShooter-NX-src
rm -rf build-switch
python3 switch/build_switch_wsl.py