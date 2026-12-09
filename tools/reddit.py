#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reddit 操作工具（官方 OAuth API）
用法：
    python3 reddit.py check                    # 检查账号状态与 karma
    python3 reddit.py post <subreddit> <标题文件> <正文文件> [flair_id]
    python3 reddit.py watch <post_id>          # 拉取帖子的全部评论
    python3 reddit.py mine                     # 列出我最近发的帖

凭据从环境变量读取，或从 ~/.reddit_env 加载：
    REDDIT_CLIENT_ID=xxx
    REDDIT_CLIENT_SECRET=xxx
    REDDIT_USERNAME=xxx
    REDDIT_PASSWORD=xxx
"""
import os
import sys
import json
import time
from pathlib import Path

try:
    import requests
except ImportError:
    sys.exit("缺少依赖：pip3 install requests")

ENV_FILE = Path.home() / ".reddit_env"


def load_env():
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

    need = ["REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET", "REDDIT_USERNAME", "REDDIT_PASSWORD"]
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        sys.exit("缺少凭据：" + ", ".join(missing) + f"\n请写入 {ENV_FILE}")


def ua():
    return f"script:ai-accord-poster:v1.0 (by /u/{os.environ['REDDIT_USERNAME']})"


class Reddit:
    def __init__(self):
        self.token = None
        self.expires = 0

    def auth(self):
        r = requests.post(
            "https://www.reddit.com/api/v1/access_token",
            auth=(os.environ["REDDIT_CLIENT_ID"], os.environ["REDDIT_CLIENT_SECRET"]),
            data={
                "grant_type": "password",
                "username": os.environ["REDDIT_USERNAME"],
                "password": os.environ["REDDIT_PASSWORD"],
            },
            headers={"User-Agent": ua()},
            timeout=30,
        )
        if r.status_code != 200:
            sys.exit(f"认证失败 HTTP {r.status_code}: {r.text[:300]}")
        d = r.json()
        if "access_token" not in d:
            sys.exit(f"认证失败（检查 client_id / secret / 账号密码）: {d}")
        self.token = d["access_token"]
        self.expires = time.time() + d.get("expires_in", 3600) - 60
        return self.token

    def get(self, path, params=None):
        if not self.token or time.time() > self.expires:
            self.auth()
        r = requests.get(
            "https://oauth.reddit.com" + path,
            params=params or {},
            headers={"Authorization": f"bearer {self.token}", "User-Agent": ua()},
            timeout=30,
        )
        if r.status_code == 429:
            sys.exit("被限流（429），等几分钟再试")
        return r

    def post(self, path, data):
        if not self.token or time.time() > self.expires:
            self.auth()
        r = requests.post(
            "https://oauth.reddit.com" + path,
            data=data,
            headers={"Authorization": f"bearer {self.token}", "User-Agent": ua()},
            timeout=30,
        )
        if r.status_code == 429:
            sys.exit("被限流（429），等几分钟再试")
        return r


def cmd_check(rd):
    r = rd.get("/api/v1/me")
    if r.status_code != 200:
        sys.exit(f"读取账号失败 HTTP {r.status_code}: {r.text[:200]}")
    d = r.json()
    created = time.strftime("%Y-%m-%d", time.gmtime(d.get("created_utc", 0)))
    age_days = (time.time() - d.get("created_utc", time.time())) / 86400
    print("=" * 46)
    print(f"账号       : u/{d.get('name')}")
    print(f"注册时间   : {created}（{age_days:.1f} 天）")
    print(f"链接 karma : {d.get('link_karma')}")
    print(f"评论 karma : {d.get('comment_karma')}")
    print(f"总 karma   : {d.get('link_karma', 0) + d.get('comment_karma', 0)}")
    print(f"是否邮箱验证: {d.get('has_verified_email')}")
    total = d.get("link_karma", 0) + d.get("comment_karma", 0)
    print("-" * 46)
    if age_days < 7:
        print("⚠ 账号注册不满 7 天，多数大版会自动移除你的帖子")
    if total < 50:
        print("⚠ karma 低于 50，r/LocalLLaMA、r/singularity 大概率拒收")
    print("=" * 46)


def cmd_post(rd, sub, title_file, body_file, flair=None):
    title = Path(title_file).read_text(encoding="utf-8").strip()
    body = Path(body_file).read_text(encoding="utf-8").strip()
    if len(title) > 300:
        sys.exit(f"标题过长（{len(title)} 字符），Reddit 上限 300")
    data = {"sr": sub, "title": title, "kind": "self", "text": body, "api_type": "json"}
    if flair:
        data["flair_id"] = flair
    r = rd.post("/api/submit", data)
    try:
        d = r.json()
    except Exception:
        sys.exit(f"发帖失败 HTTP {r.status_code}: {r.text[:300]}")
    errs = d.get("json", {}).get("errors", [])
    if errs:
        print("✗ 发帖被拒：")
        for e in errs:
            print("   ", e)
        print("\n常见原因：账号太新 / karma 不足 / 缺少 flair / 版规限制")
        return
    j = d.get("json", {}).get("data", {})
    url = j.get("url", "")
    print("✓ 提交成功")
    print(f"  帖子 ID : {j.get('id')}")
    print(f"  链接    : https://www.reddit.com{url}")
    print("\n注意：帖子可能仍被 automod 静默移除，用 watch 命令确认是否可见")


def cmd_watch(rd, post_id):
    r = rd.get(f"/comments/{post_id}", params={"limit": 100, "depth": 2})
    if r.status_code != 200:
        sys.exit(f"读取失败 HTTP {r.status_code}: {r.text[:200]}")
    d = r.json()
    post = d[0]["data"]["children"][0]["data"]
    print("=" * 60)
    print("标题:", post.get("title"))
    print("分数:", post.get("score"), "| 评论数:", post.get("num_comments"),
          "| 移除状态:", post.get("removed_by_category") or "正常")
    print("=" * 60)
    n = 0
    for c in d[1]["data"]["children"]:
        if c["kind"] != "t1":
            continue
        c = c["data"]
        n += 1
        print(f"\n[{n}] u/{c.get('author')}  ({c.get('score')} 分)")
        print(c.get("body", "")[:600])
    print(f"\n共 {n} 条顶层评论")


def cmd_mine(rd):
    r = rd.get("/user/" + os.environ["REDDIT_USERNAME"] + "/submitted", params={"limit": 10})
    for c in r.json().get("data", {}).get("children", []):
        d = c["data"]
        print(f"r/{d.get('subreddit')} | {d.get('score')}分 | {d.get('num_comments')}评 | {d.get('title')[:60]}")
        print(f"   https://www.reddit.com{d.get('permalink')}")


def main():
    load_env()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rd = Reddit()
    cmd = sys.argv[1]
    if cmd == "check":
        cmd_check(rd)
    elif cmd == "post":
        if len(sys.argv) < 5:
            sys.exit("用法: python3 reddit.py post <subreddit> <标题文件> <正文文件> [flair_id]")
        cmd_post(rd, sys.argv[2], sys.argv[3], sys.argv[4],
                 sys.argv[5] if len(sys.argv) > 5 else None)
    elif cmd == "watch":
        cmd_watch(rd, sys.argv[2])
    elif cmd == "mine":
        cmd_mine(rd)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
