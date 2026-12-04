"""Thin ctypes layer over the Linux primitives a runtime needs.

Everything here is best-effort glue: Linux exposes no Python API for
namespaces, mount(2) or clone3(2), so the prototype calls libc directly.
"""

import ctypes
import errno
import os
import signal
import sys

CLONE_NEWNS = 0x00020000
CLONE_NEWCGROUP = 0x02000000
CLONE_NEWUTS = 0x04000000
CLONE_NEWIPC = 0x08000000
CLONE_NEWUSER = 0x10000000
CLONE_NEWPID = 0x20000000
CLONE_NEWNET = 0x40000000
CLONE_INTO_CGROUP = 0x200000000

MS_BIND = 4096
MS_REC = 16384
MS_PRIVATE = 1 << 18
MS_NOSUID = 2
MS_NODEV = 4
MS_NOEXEC = 8
MNT_DETACH = 2

PR_SET_PDEATHSIG = 1
PR_CAPBSET_DROP = 24
PR_SET_NO_NEW_PRIVS = 38

SYSCALL_CLONE3 = 435  # same number on x86_64 and aarch64

SCMP_ACT_ALLOW = 0x7FFF0000
SCMP_ACT_ERRNO = 0x00050000


class CloneArgs(ctypes.Structure):
    _fields_ = [
        ("flags", ctypes.c_uint64),
        ("pidfd", ctypes.c_uint64),
        ("child_tid", ctypes.c_uint64),
        ("parent_tid", ctypes.c_uint64),
        ("exit_signal", ctypes.c_uint64),
        ("stack", ctypes.c_uint64),
        ("stack_size", ctypes.c_uint64),
        ("tls", ctypes.c_uint64),
        ("set_tid", ctypes.c_uint64),
        ("set_tid_size", ctypes.c_uint64),
        ("cgroup", ctypes.c_uint64),
    ]


_libc: ctypes.CDLL | None = None


def libc() -> ctypes.CDLL:
    global _libc
    if _libc is not None:
        return _libc
    if not sys.platform.startswith("linux"):
        raise RuntimeError("pyctr's runtime path only runs on Linux")

    handle = ctypes.CDLL(None, use_errno=True)
    handle.mount.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_ulong, ctypes.c_char_p]
    handle.mount.restype = ctypes.c_int
    handle.umount2.argtypes = [ctypes.c_char_p, ctypes.c_int]
    handle.umount2.restype = ctypes.c_int
    handle.pivot_root.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
    handle.pivot_root.restype = ctypes.c_int
    handle.unshare.argtypes = [ctypes.c_int]
    handle.unshare.restype = ctypes.c_int
    handle.sethostname.argtypes = [ctypes.c_char_p, ctypes.c_size_t]
    handle.sethostname.restype = ctypes.c_int
    handle.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
    handle.prctl.restype = ctypes.c_int
    handle.syscall.restype = ctypes.c_long
    _libc = handle
    return handle


def _b(value: str | None) -> bytes | None:
    return value.encode() if value is not None else None


def _raise(what: str) -> None:
    code = ctypes.get_errno()
    raise OSError(code, f"{what}: {os.strerror(code)}")


def mount(source: str | None, target: str, fstype: str | None = None, flags: int = 0, data: str | None = None) -> None:
    if libc().mount(_b(source), _b(target), _b(fstype), ctypes.c_ulong(flags), _b(data)) != 0:
        _raise(f"mount {target}")


def umount2(target: str, flags: int = 0) -> None:
    if libc().umount2(_b(target), flags) != 0:
        _raise(f"umount2 {target}")


def pivot_root(new_root: str, put_old: str) -> None:
    if libc().pivot_root(_b(new_root), _b(put_old)) != 0:
        _raise("pivot_root")


def unshare(flags: int) -> None:
    if libc().unshare(flags) != 0:
        _raise("unshare")


def sethostname_in(name: str) -> None:
    payload = name.encode()
    if libc().sethostname(payload, len(payload)) != 0:
        _raise("sethostname")


def no_new_privs() -> None:
    if libc().prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) != 0:
        _raise("prctl(PR_SET_NO_NEW_PRIVS)")


def drop_bounding_capabilities(keep: set[int] | None = None) -> list[int]:
    """Drop every capability from the bounding set except ``keep``."""
    keep = keep or set()
    dropped: list[int] = []
    for cap in range(0, 41):
        if cap in keep:
            continue
        if libc().prctl(PR_CAPBSET_DROP, cap, 0, 0, 0) == 0:
            dropped.append(cap)
    return dropped


def clone3(flags: int, cgroup_fd: int = -1) -> int:
    args = CloneArgs(
        flags=flags | (CLONE_INTO_CGROUP if cgroup_fd >= 0 else 0),
        exit_signal=signal.SIGCHLD,
        cgroup=cgroup_fd if cgroup_fd >= 0 else 0,
    )
    return libc().syscall(ctypes.c_long(SYSCALL_CLONE3), ctypes.byref(args), ctypes.c_size_t(ctypes.sizeof(args)))


def spawn(flags: int, cgroup_fd: int, entry) -> int:
    """clone3 into new namespaces (and optionally a cgroup); run ``entry`` in the child."""
    try:
        pid = clone3(flags, cgroup_fd)
    except Exception:  # pragma: no cover - libc call never raises, kept for clarity
        pid = -1

    if pid < 0:
        code = ctypes.get_errno()
        if code in (errno.EINVAL, errno.ENOSYS) and cgroup_fd >= 0:
            pid = clone3(flags, -1)
            if pid >= 0:
                return _forked(pid, entry)
            code = ctypes.get_errno()
        if code == errno.ENOSYS:
            raise RuntimeError("clone3 is unavailable; Linux 5.3 or newer is required")
        raise OSError(code, f"clone3: {os.strerror(code)}")

    return _forked(pid, entry)


def _forked(pid: int, entry) -> int:
    if pid != 0:
        return pid
    status = 0
    try:
        status = int(entry() or 0)
    except SystemExit as exc:
        status = int(exc.code or 0)
    except BaseException:  # noqa: BLE001 - child must never return into the parent
        import traceback

        traceback.print_exc()
        status = 127
    finally:
        os._exit(status)


def install_seccomp_blocklist(names: list[str]) -> bool:
    """Deny a list of syscalls with EPERM using libseccomp.

    This is a prototype blocklist, not Docker's default allowlist. It exists
    to show where the filter attaches, not to be a security boundary.
    """
    try:
        seccomp = ctypes.CDLL("libseccomp.so.2")
    except OSError:
        return False

    seccomp.seccomp_init.argtypes = [ctypes.c_uint32]
    seccomp.seccomp_init.restype = ctypes.c_void_p
    seccomp.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    seccomp.seccomp_syscall_resolve_name.restype = ctypes.c_int
    seccomp.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    seccomp.seccomp_rule_add.restype = ctypes.c_int
    seccomp.seccomp_load.argtypes = [ctypes.c_void_p]
    seccomp.seccomp_load.restype = ctypes.c_int

    context = seccomp.seccomp_init(SCMP_ACT_ALLOW)
    if not context:
        return False
    try:
        for name in names:
            number = seccomp.seccomp_syscall_resolve_name(name.encode())
            if number < 0:
                continue
            seccomp.seccomp_rule_add(context, SCMP_ACT_ERRNO | errno.EPERM, number, 0)
        return seccomp.seccomp_load(context) == 0
    finally:
        # No seccomp_release binding: the filter stays for this process.
        pass
