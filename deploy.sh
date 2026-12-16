#!/usr/bin/env bash
# Copy the built site to the server's /srv/portfolio, which Caddy serves at https://richardslin.com/.
# Usage:
#   DEPLOY_TARGET=user@your-server ./deploy.sh        # dry run: lists what would change, copies nothing
#   DEPLOY_TARGET=user@your-server ./deploy.sh --go   # copies for real
#   SSH_OPTS="-i ~/.ssh/richardslin_vps -o IdentitiesOnly=yes" for the tar fallback
# /srv/portfolio is owned by the login user, so no sudo is needed.
# Visitor counting (GoatCounter code rlin25) is on by default; GOATCOUNTER= ./deploy.sh --go builds without it.
set -euo pipefail
cd "$(dirname "$0")"
: "${DEPLOY_TARGET:?set DEPLOY_TARGET=user@host (the server that runs Delphi Vision)}"
REMOTE_DIR="${REMOTE_DIR:-/srv/portfolio}"
case "$REMOTE_DIR" in */portfolio) ;; *) echo "Refusing: REMOTE_DIR must end in /portfolio (got $REMOTE_DIR)"; exit 1;; esac
python3 src/build_site.py >/dev/null
test -f site/index.html && test -f site/sandbox-resting.html || { echo "Build output missing"; exit 1; }
FLAGS=(-rlz --checksum --delete --itemize-changes --chmod=D755,F644)
if [ "${1:-}" != "--go" ]; then FLAGS+=(--dry-run); echo "Dry run. Add --go to copy."; fi
if command -v rsync >/dev/null; then
  rsync "${FLAGS[@]}" site/ "$DEPLOY_TARGET:$REMOTE_DIR/"
else
  # No rsync (plain Windows Git Bash): copy with tar over ssh. Adds and overwrites; does not delete stale files.
  echo "rsync not found: copying with tar over ssh."
  if [ "${1:-}" != "--go" ]; then (cd site && find . -type f | sort); exit 0; fi
  tar -C site -cf - . | ssh ${SSH_OPTS:-} "$DEPLOY_TARGET" "tar -C '$REMOTE_DIR' -xf - && chmod -R a+rX '$REMOTE_DIR'"
fi
if [ "${1:-}" = "--go" ]; then echo "Deployed. Check https://richardslin.com/ and https://richardslin.com/delphisvision"; fi
