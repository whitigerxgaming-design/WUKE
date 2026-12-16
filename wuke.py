#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WUKE v1.3.0 - Discord Server Nuker (CLI)

AS IS, no warranty. The author is NOT responsible for any nuked server.
"""

import argparse
import asyncio
import base64
import json
import os
import platform
import random
import string
import sys
import time

try:
    import aiohttp
except ImportError:
    print("missing dependency. run: pip install aiohttp")
    sys.exit(1)

VERSION = "1.3.0"
API = "https://discord.com/api/v10"
UA = "WUKE/" + VERSION
REPO = "https://github.com/whitigerxgaming-design/WUKE"

if os.name == "nt":
    os.system("")

R = "\033[38;5;196m"
DR = "\033[38;5;88m"
G = "\033[38;5;46m"
Y = "\033[38;5;220m"
W = "\033[97m"
M = "\033[38;5;244m"
B = "\033[1m"
X = "\033[0m"

BANNER = r"""
██╗    ██╗██╗   ██╗██╗  ██╗███████╗
██║    ██║██║   ██║██║ ██╔╝██╔════╝
██║ █╗ ██║██║   ██║█████╔╝ █████╗
██║███╗██║██║   ██║██╔═██╗ ██╔══╝
╚███╔███╔╝╚██████╔╝██║  ██╗███████╗
 ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚══════╝
"""


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def c(t, col):
    return "{}{}{}".format(col, t, X)


def p(t=""):
    print(t, flush=True)


def hr(n=66):
    return c("-" * n, DR)


def ram_gb():
    try:
        if os.path.exists("/proc/meminfo"):
            with open("/proc/meminfo") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        return round(int(line.split()[1]) / 1024 / 1024, 1)
        import subprocess
        out = subprocess.check_output(["sysctl", "-n", "hw.memsize"]).decode()
        return round(int(out.strip()) / 1024 / 1024 / 1024, 1)
    except Exception:
        return "?"


def header():
    clear()
    p(c(BANNER, R))
    p(c(" WUKE v{} - AS IS, no warranty. Author not responsible for any server.".format(VERSION), W))
    p(c(" " + REPO, M))
    p(c(" The author is NOT responsible for anything you nuke.", M))
    p()
    p(c(" This box: {} core(s), {} GB RAM, {} {}".format(
        os.cpu_count(), ram_gb(), platform.system(), platform.machine()), W))
    p()


def box(title, *lines):
    width = 64
    p(c("  +" + "-" * width + "+", R))
    p(c("  | ", R) + c(title.ljust(width - 1), W) + c("|", R))
    for ln in lines:
        p(c("  | ", R) + c(ln.ljust(width - 1), M) + c("|", R))
    p(c("  +" + "-" * width + "+", R))
    p()


def ask(label, default=None):
    suffix = c(" [{}]".format(default), M) if default is not None else ""
    try:
        v = input("  " + c("> ", R) + c(label, W) + suffix + c(" ", W))
    except EOFError:
        return ""
    v = v.strip()
    return v if v else ("" if default is None else str(default))


def ask_int(label, default, lo=0, hi=500):
    while True:
        v = ask(label, default)
        try:
            n = int(v)
        except ValueError:
            p(c("    not a number", R))
            continue
        if n < lo or n > hi:
            p(c("    must be between {} and {}".format(lo, hi), R))
            continue
        return n


def ok(msg):
    p("  " + c("[+]", G) + " " + msg)


def err(msg):
    p("  " + c("[!]", R) + " " + msg)


def note(msg):
    p("  " + c("[*]", Y) + " " + msg)


def confirm(word="NUKE"):
    p()
    v = input("  " + c("type {} to confirm > ".format(word), R)).strip()
    return v.upper() == word.upper()


def rand_name(n=8):
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))


def sanitize_token(raw):
    t = raw.strip().strip('"').strip("'").replace("\n", "").replace("\r", "")
    for pre in ("Bot ", "bot ", "BOT ", "Bearer ", "bearer "):
        if t.startswith(pre):
            t = t[len(pre):]
    return t.strip()


# ----------------------------------------------------------------------------
# REST
# ----------------------------------------------------------------------------

class DiscordAPI:
    def __init__(self, token, prefix="Bot "):
        self.token = token
        self.prefix = prefix
        self.session = None

    async def open(self):
        self.session = aiohttp.ClientSession(
            headers={
                "Authorization": self.prefix + self.token,
                "User-Agent": UA,
                "Content-Type": "application/json",
            },
            timeout=aiohttp.ClientTimeout(total=30),
        )

    async def close(self):
        if self.session:
            await self.session.close()

    async def req(self, method, path, json_body=None, params=None, extra_headers=None, retries=6):
        url = API + path
        headers = dict(extra_headers or {})
        for attempt in range(retries):
            try:
                async with self.session.request(
                    method, url, json=json_body, params=params, headers=headers
                ) as r:
                    if r.status == 429:
                        try:
                            body = await r.json()
                            wait = float(body.get("retry_after", 1.0))
                        except Exception:
                            wait = 1.0
                        await asyncio.sleep(wait + 0.35)
                        continue
                    if r.status in (502, 503, 504):
                        await asyncio.sleep(1.0 + attempt)
                        continue
                    if r.status == 204:
                        return 204, None
                    txt = await r.text()
                    try:
                        data = json.loads(txt) if txt else None
                    except Exception:
                        data = txt
                    return r.status, data
            except (aiohttp.ClientError, asyncio.TimeoutError):
                await asyncio.sleep(1.0 + attempt)
        return 0, None

    async def me(self):
        st, data = await self.req("GET", "/users/@me")
        return data if st == 200 and isinstance(data, dict) else None

    async def guilds(self):
        st, data = await self.req("GET", "/users/@me/guilds")
        return data if st == 200 and isinstance(data, list) else []

    async def guild_counts(self, gid):
        st, data = await self.req("GET", "/guilds/" + gid, params={"with_counts": "true"})
        if st == 200 and isinstance(data, dict):
            return data.get("approximate_member_count") or 0
        return 0

    async def members(self, gid):
        out = []
        after = "0"
        while True:
            st, data = await self.req(
                "GET", "/guilds/{}/members".format(gid),
                params={"limit": 1000, "after": after},
            )
            if st != 200 or not isinstance(data, list) or not data:
                break
            out.extend(data)
            after = data[-1]["user"]["id"]
            if len(data) < 1000:
                break
        return out


# ----------------------------------------------------------------------------
# login
# ----------------------------------------------------------------------------

async def try_token(token):
    """Returns (api, me) or (None, None). Bot auth first, then raw auth."""
    for prefix in ("Bot ", ""):
        api = DiscordAPI(token, prefix=prefix)
        await api.open()
        me = await api.me()
       
