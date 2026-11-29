# Troop 36 MiroTalk branding

Source for the changes Scouts BSA Troop 36 (Lake Stevens, WA) makes to MiroTalk for its
public meeting sites:

- **Troop 36 Conferencing** (meeting portal), built on [MiroTalk WEB](https://github.com/miroslavpejic85/mirotalkwebrtc)
- **Troop 36 Meetings** (video rooms), built on [MiroTalk SFU](https://github.com/miroslavpejic85/mirotalksfu)

MiroTalk is licensed under the GNU Affero General Public License v3. The sites run the
stock upstream Docker images (`mirotalk/webrtc`, `mirotalk/sfu`) with the files in this
repository applied on top, so the source of what the sites run is the upstream source at
the versions in [UPSTREAM.md](UPSTREAM.md) plus this repository. The modifications here are
released under the same license (see [LICENSE](LICENSE)).

## What is here

| Path | What it changes |
|---|---|
| `web/config.patch`, `web/branding.patch` | MiroTalk WEB `backend/config.js`: names, links to the troop meeting site, hidden upstream features, logo and link-preview settings. Apply `config.patch` first. |
| `web/home.patch` | MiroTalk WEB `frontend/html/home.html`: troop wording, upstream sales sections hidden, footer with source links. |
| `css/web-home.css`, `css/sfu-pages.css` | Overrides appended to the upstream stylesheets (WEB `home.css`; SFU `landing.css`, `login.css`, `waitingRoom.css`). |
| `scripts/recolor_css.py` | Recolors an upstream stylesheet to the troop palette (blue accents to gold `#D9A740`, blue-gray backgrounds to forest green `#14271E`) and appends an override file. WEB `common.css` is recolored with nothing appended. |
| `scripts/make_topo.py` | Generates the topographic contour background tiles in `images/`. |
| `sfu/performance.patch` | MiroTalk SFU `app/src/config.js`: lower minimum and starting bitrate so weak connections step down instead of freezing. |
| `sfu/branding.env` | MiroTalk SFU `.env` branding settings (configuration, no code changes). |
| `web/` and `sfu/docker-compose.branding.yml` | Read-only mounts that put the files above into the stock containers. |
| `images/` | Troop 36 logo, icons and backgrounds (see `images/README.md`). |

## Building the served files

```sh
# WEB, from a MiroTalk WEB checkout at the version in UPSTREAM.md
patch backend/config.js < web/config.patch
patch backend/config.js < web/branding.patch
patch frontend/html/home.html < web/home.patch
python3 scripts/recolor_css.py frontend/css/home.css frontend/css/home.css --append css/web-home.css
python3 scripts/recolor_css.py frontend/css/common.css frontend/css/common.css
cp -r images frontend/Images/troop36

# SFU, from a MiroTalk SFU checkout at the version in UPSTREAM.md
for f in landing login waitingRoom; do
  python3 scripts/recolor_css.py public/css/$f.css public/css/$f.css --append css/sfu-pages.css
done
cp -r images public/images/troop36
cp app/src/config.template.js app/src/config.js && patch app/src/config.js < sfu/performance.patch
# then merge sfu/branding.env into .env
```

## Trademarks

"Scouts BSA" and the fleur-de-lis are trademarks of the Boy Scouts of America, used by
Troop 36 under the BSA unit brand guidelines. The AGPL covers the code here, not those
marks or the troop logo; please don't reuse the troop's name or logo for another site.
