#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
X/Twitter 控制器（基于 twikit，免 API key）
用法:
  python3 xbot.py login                       # 首次登录，保存 cookie
  python3 xbot.py check                       # 看账号概况 + 最近推文数据
  python3 xbot.py watch                       # 拉取所有评论/回复（盯评论区）
  python3 xbot.py search "关键词" [Latest|Top]  # 搜索帖子（找可回复的热帖）
  python3 xbot.py post "文字"                  # 发推（建议手动发，见下）
  python3 xbot.py reply <推文ID> "文字"         # 回复指定推文
凭据文件: /root/.x_creds.json  (600 权限)
Cookie 缓存: /root/.x_cookies.json
"""
import sys, os, json, asyncio

CREDS = "/root/.x_creds.json"
COOKIES = "/root/.x_cookies.json"

def load_client():
    from twikit import Client
    c = Client("en-US")
    if os.path.exists(COOKIES):
        try:
            c.set_cookies(json.load(open(COOKIES)))
            return c
        except Exception as e:
            print(f"[cookie 缓存失效: {e}]")
    if not os.path.exists(CREDS):
        print("未找到凭据。先创建 /root/.x_creds.json:")
        print('{"username":"你的用户名","email":"注册邮箱","password":"密码"}')
        sys.exit(1)
    d = json.load(open(CREDS))
    try:
        c.login(auth_info_1=d.get("username") or d.get("email"),
                auth_info_2=d.get("username"),
                password=d["password"])
    except Exception as e:
        print(f"登录失败: {e}")
        print("如果提示需要验证码，检查 X 注册邮箱里的验证邮件，然后重试。")
        sys.exit(1)
    json.dump(c.get_cookies(), open(COOKIES, "w"))
    os.chmod(COOKIES, 0o600)
    print("登录成功，cookie 已缓存（下次免登录）")
    return c

def cmd_login():
    c = load_client()
    u = c.user()
    print(f"账号: @{u.screen_name} | 显示名: {u.name}")
    print(f"粉丝: {u.followers_count} | 关注: {u.followings_count} | 推文数: {u.statuses_count}")

def cmd_check():
    c = load_client()
    u = c.user()
    print(f"账号: @{u.screen_name} | {u.name}")
    print(f"粉丝: {u.followers_count} | 关注: {u.followings_count}")
    print(f"推文总数: {u.statuses_count}")
    print("\n==== 最近 5 条推文数据 ====")
    ts = c.get_user_tweets(u.id, "Tweets")
    for t in ts[:5]:
        print(f"[{t.created_at}] ♥{t.favorite_count} 🔁{t.retweet_count} 👁{getattr(t,'view_count',None) or '?'}")
        print(f"  {t.text[:100]}")
        print(f"  id: {t.id}")

def cmd_watch():
    c = load_client()
    u = c.user()
    print(f"==== 所有回复 @{u.screen_name} 的推文 ====")
    found = False
    for t in c.search_tweet(f"to:{u.screen_name}", "Latest"):
        found = True
        print(f"\n[@{t.user.screen_name} · {t.created_at}] ♥{t.favorite_count}")
        print(f"  {t.text}")
        print(f"  推文id: {t.id} (回复我方推文 {getattr(t,'in_reply_to_status_id',None)})")
    if not found:
        print("(暂无评论)")

def cmd_search():
    c = load_client()
    q = sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "Latest"
    print(f"==== 搜索 [{q}] 模式={mode} ====")
    for t in c.search_tweet(q, mode):
        print(f"\n[@{t.user.screen_name} · 粉丝{t.user.followers_count} · {t.created_at}] ♥{t.favorite_count} 🔁{t.retweet_count}")
        print(f"  {t.text[:300]}")
        print(f"  id: {t.id}")

def cmd_post():
    c = load_client()
    text = sys.argv[2]
    print("⚠️  新号自动化发帖有风控风险。建议此功能仅在你确认后使用。")
    t = c.create_tweet(text=text)
    print(f"已发布 → id: {t.id}")

def cmd_reply():
    c = load_client()
    tid, text = sys.argv[2], sys.argv[3]
    t = c.create_tweet(text=text, reply_to=tid)
    print(f"已回复 → id: {t.id}")

def main():
    cmds = {"login": cmd_login, "check": cmd_check, "watch": cmd_watch,
            "search": cmd_search, "post": cmd_post, "reply": cmd_reply}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(0)
    asyncio.run(cmds[sys.argv[1]]())

if __name__ == "__main__":
    main()
