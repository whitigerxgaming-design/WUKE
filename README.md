# WUKE

Red terminal nuker for Discord servers. Runs on a VPS, so your own machine
stays off while a server gets flattened.

made by **WHITIGER**

---

## DISCLAIMER

> **USE IT AT YOUR OWN RISK.**
>
> WUKE deletes channels, roles and emojis, bans every member and DMs them.
> There is no undo and nothing is backed up.
>
> **The author WHITIGER is NOT responsible for any server you break.**
>
> The software is provided **AS IS**, without warranty of any kind. Test on a
> throwaway server first. See [`LICENSE`](LICENSE) for the full text.

---

## Features

- Menu driven, no commands to memorise
- Lists every server the bot is in, with member counts
- Toggle exactly what a nuke does before it runs
- Delete all channels
- Create channels, any amount, custom name
- Spam `@everyone` per channel, any amount, custom text
- Ban all members, with optional message purge
- Delete all roles, optionally create new ones
- Delete all emojis
- DM every member, custom text
- Change the server icon from a URL or local file
- Change the server name
- Quick Nuke: everything, all servers, one confirmation
- Per-run audit log reason
- Handles rate limits and 5xx retries automatically
- `0` goes back one screen from anywhere, always
- Red UI, big banner, credits on every screen

## Requirements

- Linux VPS (Debian, Ubuntu, Fedora, Alpine, anything with bash)
- Python 3.8+
- A bot token with **Administrator**
- `SERVER MEMBERS INTENT` enabled, otherwise bans and DMs do nothing

## Install

```bash
git clone https://github.com/whitigerxgaming-design/WUKE.git
cd WUKE
chmod +x install.sh
./install.sh
wukeS
