"""PID 1 entrypoint: exec a child command or wait for SIGTERM/SIGINT."""

import os
import signal
import sys
import threading


argv = sys.argv[1:]
if argv and argv[0] == "--":
    argv = argv[1:]
if argv:
    os.execvp(argv[0], argv)

stop = threading.Event()


def request_stop(signum, frame):
    stop.set()


signal.signal(signal.SIGTERM, request_stop)
signal.signal(signal.SIGINT, request_stop)

while not stop.wait(3600):
    pass
