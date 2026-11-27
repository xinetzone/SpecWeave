"""Tests for the daemonless delta.

The delta is not a standalone package: it borrows registry/layers/linux/
cgroup/runtime from the Kiri prototype. The test assembles a throwaway
package (Kiri prototype + these two files) so the merged layout is what
gets exercised.
"""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
EXTERNAL = HERE.parents[3]
KIRI_PYCTR = EXTERNAL / "retrospective-kiri-container-runtime-20261127" / "prototype" / "pyctr"
DELTA = HERE.parents[1] / "pyctr"


class DaemonlessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not KIRI_PYCTR.is_dir():
            raise unittest.SkipTest("Kiri prototype not found")
        cls.sandbox = tempfile.TemporaryDirectory()
        root = Path(cls.sandbox.name)
        shutil.copytree(KIRI_PYCTR, root / "pyctr", ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("daemonless.py", "monitor.py"):
            shutil.copy2(DELTA / name, root / "pyctr" / name)
        sys.path.insert(0, str(root))
        for module in [m for m in list(sys.modules) if m == "pyctr" or m.startswith("pyctr.")]:
            del sys.modules[module]
        import pyctr.daemonless as module

        cls.daemonless = module
        cls.data = root / "data"

    @classmethod
    def tearDownClass(cls):
        cls.sandbox.cleanup()

    def setUp(self):
        store = self.daemonless.Store(self.data)
        for record in store.list(True):
            store.remove(record["id"])

    def test_create_and_list(self):
        daemonless = self.daemonless.Daemonless(self.data)
        spec = self.daemonless.Spec(image="alpine:3.20", argv=["true"], memory=64 * 1024 * 1024)
        container_id = daemonless.store.create(spec, "demo")
        records = daemonless.ps(True)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["id"], container_id)
        self.assertEqual(records[0]["status"], "created")
        self.assertEqual(records[0]["name"], "demo")
        self.assertEqual(records[0]["spec"]["memory"], 64 * 1024 * 1024)

    def test_update_is_atomic_and_visible(self):
        store = self.daemonless.Store(self.data)
        container_id = store.create(self.daemonless.Spec(image="alpine"), "atomic")
        store.update(container_id, status="running", pid=1234, monitor_pid=1233)
        record = store.load(container_id)
        self.assertEqual(record["status"], "running")
        self.assertEqual(record["pid"], 1234)
        raw = (store.path(container_id) / "container.json").read_text(encoding="utf-8")
        self.assertNotIn(".tmp", raw)
        json.loads(raw)

    def test_remove_clears_directory(self):
        store = self.daemonless.Store(self.data)
        container_id = store.create(self.daemonless.Spec(image="alpine"), "gone")
        store.remove(container_id)
        self.assertEqual(store.list(True), [])

    def test_logs_are_empty_after_create(self):
        daemonless = self.daemonless.Daemonless(self.data)
        container_id = daemonless.store.create(self.daemonless.Spec(image="alpine"), "logs")
        directory = daemonless.store.path(container_id)
        (directory / "stdout.log").touch()
        (directory / "stderr.log").touch()
        output = daemonless.logs(container_id)
        self.assertEqual(output["stdout.log"], b"")


if __name__ == "__main__":
    unittest.main()
