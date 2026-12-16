#!/usr/bin/env bash
# WUKE installer - AS IS, no warranty.
set -euo pipefail

RED='\033[38;5;196m'; DRED='\033[38;5;88m'; DIM='\033[38;5;244m'; RST='\033[0m'

echo -e "${RED}"
cat <<'EOF'
██╗    ██╗██╗   ██╗██╗  ██╗███████╗
██║    ██║██║   ██║██║ ██╔╝██╔════╝
██║ █╗ ██║██║   ██║█████╔╝ █████╗
██║███╗██║██║   ██║██╔═██╗ ██╔══╝
╚███╔███╔╝╚██████╔╝██║  ██╗███████╗
 ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚══════╝
EOF
echo -e "${RST}"
echo -e "${DIM}WUKE installer - AS IS, no warranty. Author not responsible for any server.${RST}"
echo

if [[ $EUID -ne 0 ]]; then
  echo -e "${DRED}[!]${RST} run as root: sudo ./install.sh"
  exit 1
fi

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo -e "${DIM}[*]${RST} checking python3..."
if ! command -v python3 >/dev/null 2>&1; then
  echo -e "${DIM}[*]${RST} installing python3..."
  if command -v apt-get >/dev/null 2>&1; then
    apt-get update -y -qq && apt-get install -y -qq python3 python3-venv python3-pip
  elif command -v dnf >/dev/null 2>&1; then
    dnf install -y python3 python3-pip
  elif command -v yum >/dev/null 2>&1; then
    yum install -y python3 python3-pip
  elif command -v apk >/dev/null 2>&1; then
    apk add --no-cache python3 py3-pip
  else
    echo -e "${DRED}[!]${RST} could not detect a package manager. install python3 manually."
    exit 1
  fi
fi

echo -e "${DIM}[*]${RST} creating virtualenv..."
python3 -m venv .venv 2>/dev/null || python3 -m pip install --quiet --break-system-packages aiohttp

if [[ -d .venv ]]; then
  ./.venv/bin/pip install --quiet --upgrade pip
  ./.venv/bin/pip install --quiet -r requirements.txt
  PY="./.venv/bin/python3"
else
  PY="python3"
fi

chmod +x wuke.py run.sh || true

echo -e "${DIM}[*]${RST} linking launcher..."
cat > /usr/local/bin/wuke <<EOF
#!/usr/bin/env bash
cd "$DIR"
exec $PY "$DIR/wuke.py" "\$@"
EOF
chmod +x /usr/local/bin/wuke

echo
echo -e "${RED}done.${RST} start it with:  ${DIM}wuke${RST}"
echo -e "${DIM}or: ./run.sh${RST}"
echo
echo -e "${DIM}warning: this tool deletes things. run it on a test server first.${RST}"