#!/bin/sh
# Rehearse tools/deploy.py against a private nginx on port 8099, with the earlier page live and quantum.sister.now beside it.
# sh tests/deploy_rehearsal.sh      Needs nginx, git, curl. Uses a temporary folder and committed files only.
set -u
R=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); C=$(git -C "$R" rev-parse HEAD); bad=0
git clone -q "$R" "$T/src"; mkdir -p "$T/sister" "$T/quantum" "$T/etc/sites" "$T/snippets"
git -C "$R" show 8bba67fe1be6397865a2a68107af2fdeaee4e243:index.html > "$T/sister/index.html"; echo "# sister" > "$T/sister/README.md"; echo "<title>quantum</title>" > "$T/quantum/index.html"
cat > "$T/etc/real.conf" <<X
# server { server_name sister.now; root $T/sister; }  <- a comment with a { brace
server { listen 8099; server_name old.sister.now; return 301 "http://sister.now/{x}"; }
server {
    server_name sister.now www.sister.now;
    root $T/sister; index index.html;
    location / { try_files \$uri \$uri/ =404; } # the site
    listen 8099;
}
server { listen 8099; server_name quantum.sister.now; root $T/quantum; add_header X-Quantum "1"; location ~ \.(js|css)$ { expires 1d; } }
X
ln -s "$T/etc/real.conf" "$T/etc/sites/sister"
cat > "$T/etc/nginx.conf" <<X
pid $T/pid; error_log $T/err; events {} http { types { text/html html; application/javascript js; text/css css; application/json json; } access_log off; client_body_temp_path $T/t1; proxy_temp_path $T/t2; fastcgi_temp_path $T/t3; uwsgi_temp_path $T/t4; scgi_temp_path $T/t5; include $T/etc/sites/*; }
X
chmod -R a+rX "$T"; N="nginx -c $T/etc/nginx.conf"; $N || exit 1
D() { a=$1; shift; python3 -I "$T/src/tools/deploy.py" $a --webroot "$T/sister" --snippet "$T/snippets/sister-headers.conf" --nginx "$N" --reload "$N -s reload" --scheme http --port :8099 "$@"; }
state() { (cd "$T" && find sister quantum etc snippets \( -type f -printf '%p %m %u ' -exec sha256sum {} \; \) -o \( -type l -printf '%p -> %l\n' \) | sed "s|$T||g" | sort); curl -sS -D - -H 'Host: sister.now' localhost:8099/ | grep -v '^Date'; curl -sS -D - -H 'Host: quantum.sister.now' localhost:8099/ | grep -v '^Date'; }
check() { if [ "$2" = "$3" ]; then echo "ok    $1"; else echo "WRONG $1"; bad=1; fi; }
has() { case "$2" in *"$3"*) echo "ok    $1";; *) echo "WRONG $1: $2"; bad=1;; esac; }
state > "$T/s0"
o=$(D plan --commit $C); has "plan reports" "$o" "PLAN ONLY"; state > "$T/s"; check "plan changes nothing" "$(cat "$T/s0")" "$(cat "$T/s")"
o=$(D install --commit $C --backup "$T/b1"); has "install" "$o" "DEPLOYED $C"; [ -n "${SHOW:-}" ] && echo "$o"
check "www alias has the headers too" "$(curl -sI -H 'Host: www.sister.now' localhost:8099/ | grep -ciE '^(x-content|x-frame|referrer|permissions|content-sec)')" 5
check "a missing page has them" "$(curl -sI -H 'Host: sister.now' localhost:8099/none | grep -ciE '^(x-content|x-frame|referrer|permissions|content-sec)')" 5
check "quantum has none of them" "$(curl -sI -H 'Host: quantum.sister.now' localhost:8099/ | grep -ciE '^(x-content|x-frame|referrer|permissions|content-sec)')" 0
check "site link stays a link" "$(readlink "$T/etc/sites/sister")" "$T/etc/real.conf"
o=$(D install --commit $C --backup "$T/b2"); has "a second install works" "$o" "DEPLOYED"; check "one include line" "$(grep -c 'include.*sister-headers' "$T/etc/real.conf")" 1
o=$(D rollback --backup "$T/b2"); has "second rollback" "$o" "ROLLED BACK"; o=$(D rollback --backup "$T/b1"); has "first rollback" "$o" "as before the deployment"
sleep 1; state > "$T/s"; check "rollback restores everything" "$(cat "$T/s0")" "$(cat "$T/s")"
fail() { o=$(D install --commit $C --backup "$T/$2"); has "$1: stops" "$o" "$3"; sleep 1; state > "$T/s"; check "$1: earlier state is back" "$(cat "$T/s1")" "$(cat "$T/s")"; }
cp "$T/etc/real.conf" "$T/keep"
sed -i 's|location / {|location / { add_header X-Own 1;|' "$T/etc/real.conf"; $N -s reload; sleep 1; state > "$T/s1"; fail "headers hidden by a location block" f1 "previous deployment is back"
cp "$T/keep" "$T/etc/real.conf"; sed -i 's|server_name sister.now|server_name quantum2 quantum.sister.now sister.now|; s|server_name quantum.sister.now;|server_name q3;|' "$T/etc/real.conf"; $N -s reload; sleep 1; state > "$T/s1"; fail "block shared with quantum" f2 "shared with"
cp "$T/keep" "$T/etc/real.conf"; $N -s reload; sleep 1; state > "$T/s1"
o=$(D install --commit $(echo $C | tr 0-9a-f 1-9a-f0) --backup "$T/f3"); has "another commit: stops" "$o" "another commit"
o=$(D install --commit $C --backup "$T/sister/b"); has "backup in the web root: stops" "$o" "outside the web root"
D install --commit $C --backup "$T/b4" >/dev/null; echo x >> "$T/b4/files/index.html"; o=$(D rollback --backup "$T/b4"); has "altered backup: stops" "$o" "backup has changed"
$N -s stop; rm -rf "$T"; [ $bad = 0 ] && echo DEPLOY_REHEARSAL=PASS || { echo DEPLOY_REHEARSAL=FAIL; exit 1; }
