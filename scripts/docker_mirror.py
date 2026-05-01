#!/usr/bin/env python3
"""
渡渡鸟 Docker 镜像同步站 - 跨平台 CLI 工具
支持: Windows / macOS / Linux
依赖: Python 3.7+ (仅标准库, 无需额外安装)
"""

import json
import sys
import os
import io
import urllib.request
import urllib.error
import urllib.parse

if sys.stdout.encoding == "cp936" or sys.stdout.encoding == "gbk":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

BASE_URL = os.environ.get("DOCKER_MIRROR_BASE_URL", "https://docker.aityp.com")
API_BASE = f"{BASE_URL.rstrip('/')}/api/v1"

SITES = ["All", "gcr.io", "ghcr.io", "quay.io", "k8s.gcr.io", "docker.io",
         "registry.k8s.io", "docker.elastic.co", "skywalking.docker.scarf.sh",
         "mcr.microsoft.com", "docker.n8n.io"]

PLATFORMS = ["All", "linux/386", "linux/amd64", "linux/arm64", "linux/arm",
             "linux/ppc64le", "linux/s390x", "linux/mips64le", "linux/riscv64",
             "linux/loong64"]


def fetch(path):
    url = f"{API_BASE}{path}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "docker-mirror-cli/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"HTTP错误 {e.code}: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"请求失败: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print("响应不是有效 JSON", file=sys.stderr)
        sys.exit(1)


def cmd_website():
    data = fetch("/website")
    print(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"\n镜像源: {len(data.get('mirror_site', []))} 个")
    print(f"总镜像数: {data.get('total_image_count', 'N/A')}")
    print(f"总大小: {data.get('total_image_size', 'N/A')}")
    print(f"支持架构: {', '.join(data.get('supported_arch', []))}")


def cmd_health():
    data = fetch("/health")
    print(json.dumps(data, ensure_ascii=False, indent=2))
    ok = data.get("status") == 200 or data.get("error") == False
    if ok:
        print("\n[OK] 服务正常")
    else:
        print("\n[ERR] 服务异常")


def cmd_latest():
    data = fetch("/latest")
    for item in data[:10]:
        print(f"  {item.get('name', 'N/A')}")
    print(f"\n共 {len(data)} 条 (显示前10条)")


def cmd_today():
    data = fetch("/today")
    print(f"今日同步: {len(data)} 个")
    for item in data[:10]:
        print(f"  {item.get('name', 'N/A')}")


def cmd_wait():
    data = fetch("/wait")
    if not data:
        print("[OK] 队列为空")
    else:
        print(f"等待队列: {len(data)} 个")
        for item in data[:20]:
            print(f"  {item.get('name', 'N/A')}")


def cmd_error():
    data = fetch("/error")
    if not data:
        print("[OK] 无错误记录")
    else:
        print(f"错误记录: {len(data)} 条")
        for item in data[:10]:
            print(f"  {item.get('name', 'N/A')}: {item.get('error', 'N/A')}")


def cmd_ip():
    data = fetch("/ip")
    print(f"你的外网IP: {data.get('ip', 'N/A')}")
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_email():
    if len(sys.argv) < 3:
        print("用法: docker_mirror.py email <邮箱地址>", file=sys.stderr)
        sys.exit(1)
    addr = sys.argv[2]
    data = fetch(f"/email/{urllib.parse.quote(addr)}")
    if not data:
        print(f"未找到邮箱 {addr} 的同步记录")
    else:
        print(f"邮箱 {addr} 的同步记录 ({len(data)} 条):")
        for item in data[:20]:
            print(f"  {item.get('name', 'N/A')}")


def cmd_image():
    if len(sys.argv) < 3:
        print("用法: docker_mirror.py image <搜索词> [站点] [平台]", file=sys.stderr)
        sys.exit(1)
    search = sys.argv[2]
    site = sys.argv[3] if len(sys.argv) > 3 else ""
    platform = sys.argv[4] if len(sys.argv) > 4 else ""
    params = {"search": search}
    if site:
        params["site"] = site
    if platform:
        params["platform"] = platform
    query = urllib.parse.urlencode(params)
    raw = fetch(f"/image?{query}")
    results = raw.get("results", [])
    if not results:
        print(f"未找到匹配的镜像: {search}")
    else:
        total = raw.get("count", len(results))
        print(f"找到 {total} 个镜像 (显示前20个):\n")
        print("  ⚠ 注意: 查询到的 `latest` 标签镜像可能不是 Docker Hub 上的最新版,")
        print("    这是镜像站的同步快照, 版本可能滞后于官方.\n")
        for item in results[:20]:
            source = item.get("source", "N/A")
            platform = item.get("platform", "")
            size = item.get("size", "")
            mirror = item.get("mirror", "")
            line = f"  {source}"
            if platform:
                line += f"  [{platform}]"
            if size:
                line += f"  ({size})"
            print(line)
            if mirror:
                print(f"     -> {mirror}")
        print()


def show_help():
    print(r"""
  渡渡鸟 Docker 镜像同步站 - CLI 工具
  ====================================

用法:
  python docker_mirror.py website          网站信息与统计
  python docker_mirror.py health           健康检查
  python docker_mirror.py latest           最新同步
  python docker_mirror.py today            今日同步
  python docker_mirror.py wait             等待队列
  python docker_mirror.py error            错误记录
  python docker_mirror.py ip               获取外网IP
  python docker_mirror.py email <地址>      查询邮箱同步记录
  python docker_mirror.py image <搜索词> [站点] [平台]  查询镜像

站点参数: All, docker.io, gcr.io, ghcr.io, quay.io, k8s.gcr.io, ...
平台参数: All, linux/amd64, linux/arm64, linux/arm, ...

环境变量:
  DOCKER_MIRROR_BASE_URL  覆盖默认站点 (默认: https://docker.aityp.com)

示例:
  python docker_mirror.py image python:3.12
  python docker_mirror.py image python docker.io linux/arm64
  python docker_mirror.py email my@email.com
    """)


CMDS = {
    "help": show_help,
    "website": cmd_website,
    "health": cmd_health,
    "latest": cmd_latest,
    "today": cmd_today,
    "wait": cmd_wait,
    "error": cmd_error,
    "ip": cmd_ip,
    "email": cmd_email,
    "image": cmd_image,
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        show_help()
        return
    cmd = sys.argv[1]
    if cmd in CMDS:
        CMDS[cmd]()
    else:
        print(f"未知命令: {cmd}\n", file=sys.stderr)
        show_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
