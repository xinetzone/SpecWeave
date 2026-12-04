"""pyctr - a teaching-sized container runtime written in Python.

The package mirrors the three ideas extracted from Kiri:

1. one hop from API to process (no containerd, no shim, no runc);
2. a Docker Engine API subset instead of a rewritten CLI;
3. layers unpacked once, containers assembled with overlayfs + clone3.

Only the Linux code paths are complete; everything in ``layers`` and
``registry`` is pure Python and testable on any OS.
"""

__version__ = "0.1.0"
