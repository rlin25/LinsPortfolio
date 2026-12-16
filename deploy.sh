#!/usr/bin/env bash
# Copy the built site to the server's /srv/portfolio, which Caddy serves at https://richardslin.com/.
# Usage:
#   DEPLOY_TARGET=user@your-server ./deploy.sh        # dry run: lists what would change, copies nothing
#   DEPLOY_TARGET=user@your-server ./deploy.sh --go   # copies for real
# Optional: GOATCOUNTER=richardslin ./deploy.sh --go  rebuilds with visitor counting switched on.
set -euo pipefail
cd "$(dirname "$0")"
: "${DEPLOY_TARGET:?set DEPLOY_TARGET=user@host (the server that runs Delphi Vision)}"
REMOTE_DIR="${REMOTE_DIR:-/srv/portfolio}"
case "$REMOTE_DIR" in */portfolio) ;; *) echo "Refusing: REMOTE_DIR must end in /portfolio (got $REMOTE_DIR)"; exit 1;; esac
python3 src/build_site.py >/dev/null
test -f site/index.html && test -f site/sandbox-resting.html || { echo "Build output missing"; exit 1; }
FLAGS=(-rlz --checksum --delete --itemize-changes --chmod=D755,F644 --rsync-path="sudo rsync")
if [ "${1:-}" != "--go" ]; then FLAGS+=(--dry-run); echo "Dry run. Add --go to copy."; fi
rsync "${FLAGS[@]}" site/ "$DEPLOY_TARGET:$REMOTE_DIR/"
if [ "${1:-}" = "--go" ]; then echo "Deployed. Check https://richardslin.com/ and https://richardslin.com/delphisvision"; fi
