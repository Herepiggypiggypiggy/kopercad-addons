<p align="center">
  <img src="docs/images/lockup.png" alt="KoperCAD by KoperVonk" width="420">
</p>

# KoperCAD add-ons

The catalogue of optional add-ons for [KoperCAD](https://github.com/Herepiggypiggypiggy/kopercad), the
local-first electrical CAD program. Add-ons are not part of the installer, the portable zip or the latest
build: the base program stays small, and you install only the kits you want.

<p align="center">
  <img src="docs/images/addons-available.png" alt="The KoperCAD Add-ons window with the Available list at the bottom left showing Controllers 0.2.0 and an Install button" width="760">
  <br>
  <sub>File &gt; Add-ons... lists what is on offer under <b>Available</b>. Nothing is fetched until you press Refresh.</sub>
</p>

## Available kits

| Kit | Version | What it adds | Where you find it |
| --- | --- | --- | --- |
| [**Controllers**](addons/controllers/README.md) | 0.2.0 | Virtual operator controllers for the live view: a generic radio with rockers, E-stop and main/start, simulated by a sandboxed engine. A stand-in for wiring and logic, not a vendor product. | Simulate > Radio panel (`Ctrl+K` "Radio panel") |

More kits are listed here as they are published. The program reads [`index.json`](index.json), which is
the source of truth for versions, sizes and checksums.

## Install an add-on

1. In KoperCAD open **File > Add-ons...** (or press `Ctrl+K` and type "Add-ons").
2. At the foot of the list under **Available**, press **Refresh**, then **Install** next to the kit you want.
3. The install prompt shows the publisher, what the add-on may do and its fingerprint. An unsigned package
   needs the **I trust this file** tick. Press **Install**; the add-on is turned on straight away.

<p align="center">
  <img src="docs/images/addons-install-prompt.png" alt="The install prompt for Controllers 0.2.0: publisher, what it asks to do, runs in a sandbox, fingerprint and the I trust this file tick" width="560">
</p>

The download is checked against the size and SHA-256 in the index before the prompt appears, and every file is
checked again at each start. Everything is per user and needs **no administrator rights**: downloads are kept
under `%LOCALAPPDATA%\KoperCAD\downloads` and installed add-ons under `%LOCALAPPDATA%\KoperCAD\addons`.

**Offline?** Download the `.kcaddon` file from the [Releases](../../releases) page and use **Install from
file...** in the same window, or `kopercad-cli addons install <file>`. A company can mirror the catalogue by
setting `KOPERCAD_ADDON_INDEX` to an https address or a file path.

<p align="center">
  <img src="docs/images/addons-installed.png" alt="The Add-ons window after installing Controllers 0.2.0: on, what it may do, what it adds and the checked files" width="760">
</p>

## Signing: unsigned for now

Packages can carry an Ed25519 signature from the publisher. The KoperVonk signing key has not been created yet,
so **all packages here are currently published unsigned**. The program says so in the install prompt ("Unsigned,
from file: the package has no signature") and asks for the explicit **I trust this file** tick. Integrity is
still checked: the catalogue holds the SHA-256 of every package and the program refuses a download that does not
match. Once the key exists the publish workflow signs packages automatically and the prompt will show the
publisher as verified. See `docs/design/addons-signing.md` in the main repository.

## What it looks like in use

<p align="center">
  <img src="docs/images/controllers-radio-panel.png" alt="KoperCAD with the Controllers add-on installed: the Radio panel docked on the right with E-stop, main/start, a hoist selector and two-step rockers" width="760">
  <br>
  <sub>The Controllers add-on: the Radio panel next to the Add-ons window. Press a rocker and the signals follow.</sub>
</p>

## How this repository works

```
index.json                  the catalogue the program reads (format 1)
addons/<id>/README.md       one folder per add-on: what it does and where its source lives
scripts/update_index.py     adds a package's row (version, size, sha256, url) to index.json
.github/workflows/
  publish.yml               builds an add-on from the main repository, attaches the .kcaddon to a
                            release <id>-<version> and updates index.json
  check.yml                 checks index.json on every pull request
```

**Publishing** (maintainers): Actions > *publish* > Run workflow, with the add-on id (for example
`controllers`) and the branch or tag of the main repository to build from. The workflow builds the package with
that repository's `scripts/build-<id>-addon.sh`, creates the release, and commits the new `index.json` row. The
add-on sources live in the main repository under `addons/<id>/`; this repository holds the catalogue and the
release files only.

To add a new kit: open a pull request here with `addons/<id>/README.md`, then publish it as above once its
sources are on the main repository.

## Licence

`MIT OR Apache-2.0`, at your option. See [`LICENSE-MIT`](LICENSE-MIT) and [`LICENSE-APACHE`](LICENSE-APACHE).
Copyright holder: KoperVonk.
