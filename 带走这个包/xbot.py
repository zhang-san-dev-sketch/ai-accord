#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
X/Twitter 控制器（twikit 2.x async 版，免官方 API key）
用法:
  python3 xbot.py login                        # 首次登录，保存 cookie
  python3 xbot.py check                        # 账号概况 + 最近推文数据
  python3 xbot.py watch                        # 拉取所有回复（盯评论区）
  python3 xbot.py search "关键词" [Latest|Top]  # 搜索帖子
  python3 xbot.py post "文字"                   # 发推（谨慎）
  python3 xbot.py reply <推文ID> "文字"          # 回复
凭据: /root/.x_creds.json (600) | Cookie: /root/.x_cookies.json (600)
"""
import sys, os, json, asyncio

CREDS = "/root/.x_creds.json"
COOKIES = "/root/.x_cookies.json"

async def load_client():
    from twikit import Client
    c = Client("en-US")
    if os.path.exists(COOKIES):
        try:
            c.set_cookies(json.load(open(COOKIES)))
            # 验证 cookie 是否有效
            await c.user()
            return c
        except Exception:
            print("[cookie 缓存失效，重新登录]")
    if not os.path.exists(CREDS):
        print("未找到凭据。先创建 /root/.x_creds.json:")
        print('{"username":"你的用户名","password":"密码"}')
        sys.exit(1)
    d = json.load(open(CREDS))
    try:
        await c.login(auth_info_1=d["username"], auth_info_2=d["username"],
                      password=d["password"])
    except Exception as e:
        print(f"登录失败: {e}")
        print("如提示需要验证码，去 X 注册邮箱查收验证邮件后重试。")
        sys.exit(1)
    json.dump(c.get_cookies(), open(COOKIES, "w"))
    os.chmod(COOKIES, 0o600)
    print("登录成功，cookie 已缓存")
    return c

async def cmd_login():
    c = await load_client()
    u = await c.user()
    print(f"账号: @{u.screen_name} | 显示名: {u.name}")
    print(f"粉丝: {u.followers_count} | 关注: {u.followings_count} | 推文数: {u.statuses_count}")

async def cmd_check():
    c = await load_client()
    u = await c.user()
    print(f"账号: @{u.screen_name} | {u.name}")
    print(f"粉丝: {u.followers_count} | 关注: {u.followings_count} | 推文: {u.statuses_count}")
    print("\n==== 最近 5 条推文数据 ====")
    ts = await c.get_user_tweets(u.id, "Tweets")
    for t in ts[:5]:
        vc = getattr(t, "view_count", None)
        print(f"[{t.created_at}] ♥{t.favorite_count} 🔁{t.retweet_count} 👁{vc if vc is not None else '?'}")
        print(f"  {t.text[:100]}")
        print(f"  id: {t.id}")

async def cmd_watch():
    c = await load_client()
    u = await c.user()
    print(f"==== 所有回复 @{u.screen_name} 的推文 ====")
    found = False
    for t in await c.search_tweet(f"to:{u.screen_name}", "Latest"):
        found = True
        rid = getattr(t, "in_reply_to_status_id", None)
        print(f"\n[@{t.user.screen_name} · {t.created_at}] ♥{t.favorite_count}")
        print(f"  {t.text}")
        print(f"  id: {t.id} (回复我方推文 {rid})")
    if not found:
        print("(暂无评论)")

async def cmd_search():
    c = await load_client()
    q = sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "Latest"
    print(f"==== 搜索 [{q}] 模式={mode} ====")
    for t in await c.search_tweet(q, mode):
        print(f"\n[@{t.user.screen_name} · 粉丝{t.user.followers_count} · {t.created_at}] ♥{t.favorite_count} 🔁{t.retweet_count}")
        print(f"  {t.text[:300]}")
        print(f"  id: {t.id}")

async def cmd_post():
    c = await load_client()
    t = await c.create_tweet(text=sys.argv[2])
    print(f"已发布 → id: {t.id}")

async def cmd_reply():
    c = await load_client()
    t = await c.create_tweet(text=sys.argv[3], reply_to=sys.argv[2])
    print(f"已回复 → id: {t.id}")

async def main():
    cmds = {"login": cmd_login, "check": cmd_check, "watch": cmd_watch,
            "search": cmd_search, "post": cmd_post, "reply": cmd_reply}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        return
    await cmds[sys.argv[1]]()

if __name__ == "__main__":
    asyncio.run(main())
