#!/bin/sh
# Install the six site files of one commit on the server, or put the previous ones back.
#
#   sh deploy.sh install  COMMIT WEBROOT BACKUP_DIR     BACKUP_DIR: a new folder outside WEBROOT; it keeps the previous files
#   sh deploy.sh rollback WEBROOT BACKUP_DIR
#
# Run from a clone that holds COMMIT, as a user who may write to WEBROOT. nginx stays as it is. Only these files are touched:
FILES="app.js records.js style.css records/index.json records/rlt-rl-001bd.json index.html"      # index.html last
set -eu
stop() { echo "STOPPED: $*" >&2; exit 1; }
put() { mkdir -p "$(dirname "$2")"; cp "$1" "$2.new-$$"; chmod 644 "$2.new-$$"; mv -f "$2.new-$$" "$2"; }
case "${1:-}" in
install)
  [ $# = 4 ] || stop "usage: install COMMIT WEBROOT BACKUP_DIR"
  C=$(git rev-parse --verify "$2^{commit}"); W=$(cd "$3" && pwd -P); B=$4
  [ -f "$W/index.html" ] || stop "$W has no index.html; is this the web root?"
  grep -q "<title>sister.now" "$W/index.html" || stop "$W/index.html is another site"
  [ ! -e "$B" ] || stop "$B exists already"
  mkdir -p "$B/files" "$B/next"; B=$(cd "$B" && pwd -P)
  case "$B/" in "$W"/*) rm -r "$B"; stop "the backup folder is inside the web root";; esac
  for f in $FILES; do mkdir -p "$(dirname "$B/next/$f")"; git show "$C:$f" > "$B/next/$f"; done
  for f in $FILES; do [ ! -f "$W/$f" ] || { mkdir -p "$(dirname "$B/files/$f")"; cp -p "$W/$f" "$B/files/$f"; cmp "$W/$f" "$B/files/$f"; }; done
  (cd "$B/files" && find . -type f -exec sha256sum {} +) > "$B/SHA256SUMS"; echo "$C" > "$B/deployed-commit"; : > "$B/complete"
  for f in $FILES; do put "$B/next/$f" "$W/$f"; done
  for f in $FILES; do cmp "$B/next/$f" "$W/$f"; done
  chmod 755 "$W/records"; echo "previous files kept in $B:"; cat "$B/SHA256SUMS"; echo "DEPLOYED $C";;
rollback)
  [ $# = 3 ] || stop "usage: rollback WEBROOT BACKUP_DIR"
  W=$(cd "$2" && pwd -P); B=$(cd "$3" && pwd -P); [ -f "$B/complete" ] || stop "$B holds no complete backup"
  (cd "$B/files" && sha256sum -c "$B/SHA256SUMS" --quiet) || stop "the backup has changed"
  put "$B/files/index.html" "$W/index.html"                                                   # index.html first
  for f in $FILES; do if [ -f "$B/files/$f" ]; then put "$B/files/$f" "$W/$f"; else rm -f "$W/$f"; fi; done
  rmdir "$W/records" 2>/dev/null || :; echo "ROLLED BACK; now serving:"; sha256sum "$W/index.html";;
*) sed -n '2,8p' "$0"; exit 64;;
esac
