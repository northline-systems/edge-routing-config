#!/usr/bin/env bash
set -euo pipefail

config="${CONFIG_PATH:-/etc/nginx/conf.d/301-inference-proxy.conf}"
access_log="${ACCESS_LOG_PATH:-/var/log/nginx/model-large/access.log}"
helper="${HELPER_PATH:-/usr/local/sbin/inference-upstream-guard.py}"
threshold="${ERROR_THRESHOLD:-20}"
window_lines="${WINDOW_LINES:-2000}"

token_for() {
  case "$1" in
    model-large-01) echo "model-large-01.ops.example.net:5180" ;;
    model-large-02) echo "model-large-02.ops.example.net:5180" ;;
    model-large-03) echo "model-large-03.ops.example.net:5180" ;;
    model-large-04) echo "model-large-04.ops.example.net:5180" ;;
  esac
}

changed=0
while read -r name count; do
  token="$(token_for "$name")"
  if [[ -z "$token" ]]; then
    continue
  fi

  if ! grep -q "server ${token} .* down;" "$config"; then
    sed -i "s#server ${token};#server ${token} down;#" "$config"
    echo "marked ${name} down after ${count} recent errors"
    changed=1
  fi
done < <(tail -n "$window_lines" "$access_log" | "$helper" "$threshold")

if (( changed )); then
  systemctl reload nginx
fi
