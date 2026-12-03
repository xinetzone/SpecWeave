"""从 cdp.mjs api 抓包结果里提取课节音轨地址。

用法：
  python extract_audio_urls.py <api-dump.json> [--head] [--json]

  <api-dump.json>  cdp.mjs api 写出的文件
  --head           对每条音轨地址发 HEAD 请求，打印状态码、类型与字节数
  --json           以 JSON 数组输出

仅用标准库；HEAD 请求显式禁用代理并携带 Referer / UA。
接口名与字段名只作为线索：它们会随平台版本变化，以抓包结果为准。
"""

import argparse
import json
import sys
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/159 Safari/537.36"


def iter_records(dump):
    """遍历抓包结果，产出含 video_info 的 dict。"""
    for url, item in dump.items():
        body = item.get("body") if isinstance(item, dict) else None
        if not body or "detail_info" not in url:
            continue
        try:
            data = json.loads(body).get("data") or {}
        except (ValueError, AttributeError):
            continue
        info = data.get("video_info")
        if isinstance(info, dict):
            yield url, info


def head(url, referer, timeout=25):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA, "Referer": referer})
    try:
        with opener.open(req, timeout=timeout) as r:
            return {"status": r.status, "type": r.headers.get("Content-Type"), "length": r.headers.get("Content-Length")}
    except Exception as e:  # noqa: BLE001 - 如实报告失败原因
        return {"status": "ERR", "error": str(e)[:160]}


def fmt_len(sec):
    try:
        s = int(sec)
    except (TypeError, ValueError):
        return str(sec)
    return f"{s // 60:02d}:{s % 60:02d} ({s}s)"


def main():
    ap = argparse.ArgumentParser(description="提取课节音轨地址")
    ap.add_argument("dump")
    ap.add_argument("--head", action="store_true", help="对音轨地址发 HEAD 请求")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    a = ap.parse_args()

    try:
        dump = json.load(open(a.dump, encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"ERR cannot read dump: {e}", file=sys.stderr)
        return 2
    if not isinstance(dump, dict):
        print("ERR dump root is not an object", file=sys.stderr)
        return 2

    rows = []
    for url, info in iter_records(dump):
        referer = url.split("/xe.")[0] + "/" if "/xe." in url else ""
        row = {
            "file_name": info.get("file_name"),
            "resource_id": info.get("resource_id"),
            "is_drm": info.get("is_drm"),
            "video_length": info.get("video_length"),
            "audio_url": info.get("video_audio_url"),
        }
        if a.head and row["audio_url"]:
            row["head"] = head(row["audio_url"], referer)
        rows.append(row)

    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        return 0
    if not rows:
        print("NO detail_info response with video_info in dump")
        return 1
    for i, r in enumerate(rows, 1):
        print(f"[{i}] {r['file_name']}")
        print(f"    resource_id : {r['resource_id']}")
        print(f"    is_drm      : {r['is_drm']}")
        print(f"    length      : {fmt_len(r['video_length'])}")
        print(f"    audio_url   : {'YES' if r['audio_url'] else 'NONE'}")
        if r.get("head"):
            print(f"    HEAD        : {r['head']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
