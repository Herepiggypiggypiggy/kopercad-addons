<p align="center">
  <img src="docs/images/lockup-addons.png" alt="KoperCAD Add-ons" width="420">
</p>

# KoperCAD add-ons

The catalogue of optional add-ons for [KoperCAD](https://github.com/Herepiggypiggypiggy/kopercad), the
local-first electrical CAD program. Add-ons are not part of the installer, the portable zip or the latest
build: the base program stays small, and you install only the kits you want.

<p align="center">
  <img src="docs/images/radio-hoist-up.png" alt="The Radio panel of the Controllers add-on with main on and the hoist rocker held at step 2, the Up slow and Up fast lamps lit" width="320">
  <br>
  <sub>The Controllers add-on at work: main on, hoist rocker held at step 2, the Up slow and Up fast lamps lit.</sub>
</p>

## Available kits

| Kit | Version | What it adds | Where you find it |
| --- | --- | --- | --- |
| [**Controllers**](addons/controllers/README.md) | 0.2.0 | Virtual operator controllers for the live view: a generic radio with rockers, E-stop and main/start, simulated by a sandboxed engine. A stand-in for wiring and logic, not a vendor product. | Simulate > Radio panel (`Ctrl+K` "Radio panel") |

More kits are listed here as they are published. The program reads [`index.json`](index.json), which is
the source of truth for versions, sizes and checksums.

## In progress

Planned kits, not installable yet. Each one will bring its own examples, templates, wizards, part libraries
and lessons; the engines, checks and standards stay in KoperCAD itself, so a project always opens without any
kit. Every number the kits compute is tagged exact or estimate, and part rows carry their source.

### Crane kit

- **Live 3D crane simulation**: bridge, trolley and hoist moving in 3D, driven by the real motor, drive and
  brake simulation and tied to the schematic, the radio and the Cogs logic.
- **Crane configurator**: type, capacity, duty class, speeds and drives in; sized motors, brakes, drives,
  protection and cables out, plus schematic, cabinet, 3D scene, report and safety functions.
- **Examples and templates**: overhead single and double girder, jib, gantry, monorail and two cranes on one
  runway, each with a walkthrough and a fault-finding project.
- **Duty class and motor check**, a retrofit helper and a runway and approach-distance editor.
- **Parts, Cogs and safety**: hoist and brake motors, drives, radios and limit switches; Cogs for two-speed
  hoist, slack rope, overload and anti-collision; a safety function set (E-stop, ultimate limits, brake
  monitoring, STO/SS1).
- **Lessons and reports**: a crane lesson track from anatomy to commissioning, a data sheet and inspection
  checklists.

### PLC and controllers

- **Vendor module libraries** for Siemens, Beckhoff, WAGO, Phoenix Contact, Rockwell, Mitsubishi and Omron,
  with channels, supply currents, heat and a source on every row.
- **Wizards** for I/O planning, the 24 V power budget, bus topology (PROFINET, EtherCAT, Modbus, IO-Link) and
  analog loops, each producing ordinary drawn pages and I/O lists.
- **Examples and templates** per family, such as a compact machine PLC, remote I/O and a safety PLC cell.
- **Cogs and exports**: analog loop, remote I/O node and bus-lost behaviour; tag lists per family.
- **PLC lesson track** from addressing and analog signals to fault finding and retrofit.

### Building and installation

- **Board wizard**: supply, rooms and loads in; a complete distribution board out, with schematic, cable
  sizing, phase balance, cabinet layout, labels and a check report. Plus a circuit wizard and a room load list.
- **Checks** for RCD type and leakage, selectivity, voltage drop, spare ways and disconnection time, driven by
  editable rule tables marked verified or unverified.
- **Examples**: apartment and house boards (heat pump, PV, EV charger), a small office, a shop and a meter
  cabinet with a sub-board.
- **Part libraries** for MCBs, RCDs, RCBOs, surge arresters and modular enclosures, and a door schedule and
  inspection record.
- **Installation lesson track**.

### Process and pumping

- **Pump station configurator**: duty point, pump and drive choice, duty/standby scheme, level control and
  wet-well size in; a full project and a running simulation out, with levels filling and pumps alternating.
- **Calculations** (estimates, tested against hand values): pump and system curves, affinity laws, NPSH
  margin, starts per hour and motor start dip.
- **Examples**: pump station, water treatment plant and ventilation unit, with water treatment and
  ventilation configurators to follow.
- **Part libraries**, a Process lesson track and safety functions such as dry-run and high-level.

### Conveyors and packaging

- **Live 3D line simulation**: products ride belts and rollers, queue, accumulate, jam and exit, with
  sensors, stations and counters tied to the schematic, Cogs and PLC program, plus fault injection.
- **Line configurator**: sections, drives, sensors and accumulation in; schematic, sized drives, cabinet, 3D
  scene and a throughput report out.
- **Examples**: conveyor line, bottle filling line with PLC program, packaging line and sorting line.
- **Parts, Cogs and safety**: gear motors, sensors and pull cords; zero-pressure and jam logic; e-stop and
  pull-cord zones.
- **Throughput and buffer check** and a Machines lesson track.

### MCC and switchgear

- **Lineup configurator**: supply and a feeder table (pasted or imported from Excel) in; protection, starters,
  cables, schematic pages, sectioned cabinet layout, busbar and heat out. Plus a main distribution board
  configurator and a feeder wizard.
- **3D lineup walkthrough**: section by section, doors open, withdrawable units racked in and out, busbar
  cutaways.
- **Simulation**: staggered and priority starts with the live voltage dip, trips and restoration, and a
  maintenance isolation trainer.
- **Examples**: a 21-feeder production hall MCC, a drawer-type MCC, a main distribution board, a process
  plant MCC and a generator change-over board.
- **Parts and lessons**: withdrawable units, busbars, breakers and soft starters; an MCC and switchgear track.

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

## More of the Controllers add-on

<p align="center">
  <img src="docs/images/radio-contacts.png" alt="The Contacts tab of the Radio panel: which slow and fast contacts a two-step rocker closes at off, step 1 and step 2" width="320">
  <br>
  <sub>The Contacts tab shows what a two-step rocker closes. The tab belongs to the add-on, not the base program.</sub>
</p>

## How this repository works

```
index.json                  the catalogue the program reads (format 1)
packages/<id>-<version>.kcaddon   the package files the index points at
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
