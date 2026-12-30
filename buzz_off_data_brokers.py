#!/usr/bin/env python3
"""Family-friendly entry point for this fork: runs the upstream launcher next to this file.

    python buzz_off_data_brokers.py          the menu
    python buzz_off_data_brokers.py --help   every command

The package and upstream launcher keep their original names so this fork merges cleanly with upstream.
Records go in ~/.buzz_off_data_brokers unless FDB_HOME says otherwise."""
import os
import runpy
from pathlib import Path

os.environ.setdefault('FDB_HOME', str(Path.home() / '.buzz_off_data_brokers'))
runpy.run_path(str(Path(__file__).resolve().parent / 'fuck_data_brokers.py'), run_name='__main__')
