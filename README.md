# WUKE

Red CLI Discord server nuker. Runs on a VPS so your own PC can stay off.

> ## DISCLAIMER
> **USE IT AT YOUR OWN RISK.** WUKE deletes channels, roles and emojis, bans
> every member and DMs them. There is no undo.
> **The author is NOT responsible for any server you break.**
> The software is provided **AS IS**, without warranty of any kind.
> Always test on a throwaway server first.

## What it does

Give it a bot token. It logs in, lists every server the bot is in, and lets you
pick one (or all of them) by number. Then a toggle menu:

1. delete all channels
2. create channels (you choose how many)
3. spam `@everyone` (you choose how many per channel)
4. ban all members (you choose whether to purge their messages)
5. delete all roles
6. create roles (you choose how many)
7. delete all emojis
8. DM every member
9. change the server icon (URL or local file)
10. change the server name

Nothing runs until you type `NUKE`.

## Requirements

- A VPS / Linux box (Ubuntu, Debian, Fedora, Alpine, anything with bash)
- Python 3.8+
- A bot token with **Administrator** on the target server
- `SERVER MEMBERS INTENT` enabled in the Developer Portal, otherwise member
  listing and bans/DMs return nothing

## Install

```bash
git clone https://github.com/whitigerxgaming-design/WUKE.git
cd WUKE
chmod +x install.sh
./install.sh
wuke