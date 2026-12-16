# richardslin.com

Static portfolio site, served by Caddy on the Delphi's Vision server from `/srv/portfolio` (see `DEPLOY.md` in rlin25/DelphisVision).

- `src/`: the generator. `build_site.py` writes every page into `site/`.
  - `base.html` holds the hero, Sophie's World, research and contact sections.
  - `projects.json` holds the project pages.
  - `archdata.py` holds the architecture diagrams, and `archblock.py` renders them.
- `site/`: the built pages, committed so the deployed version is always visible in git.
- `deploy.sh`: rebuilds and copies `site/` to the server with rsync. It does a dry run unless you pass `--go`.

```
python3 src/build_site.py                          # rebuild site/
DEPLOY_TARGET=user@server ./deploy.sh              # preview changes
DEPLOY_TARGET=user@server ./deploy.sh --go         # deploy
GOATCOUNTER= DEPLOY_TARGET=... ./deploy.sh --go   # without visitor counts (on by default, code rlin25)
```

`sandbox-resting.html` is the page Caddy shows at /delphisvision while the sandbox is down.
