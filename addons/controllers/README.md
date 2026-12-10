# Controllers

Virtual operator controllers for KoperCAD's live view. Version 0.2.0, publisher KoperVonk, needs KoperCAD with
add-on API 2.

<p align="center">
  <img src="../../docs/images/controllers-radio-panel.png" alt="The Radio panel of the Controllers add-on: E-stop, reset E-stop, stop, main/start, hoist select and two-step rockers" width="760">
</p>

## What it does

- A **generic radio** panel: E-stop and reset, stop, main/start, a rotary hoist selector and a two-step spring
  rocker per motion (hoist, bridge and more), with lamps for the signals the engine answers with.
- Tabs for **Motions**, **Keys** (the keyboard map) and **Contacts** (what a two-step rocker closes).
- The controller logic runs in a **sandboxed WebAssembly engine** with a step budget, so it cannot touch your
  files or the network.

It simulates the wiring and logic of a generic radio, not a radio protocol, receiver firmware or any vendor
product.

## Install and find it

File > Add-ons... > Available > Refresh > Install (see the [main README](../../README.md#install-an-add-on)).
Then **Simulate > Radio panel** or `Ctrl+K` "Radio panel".

## Source

Built from [`addons/controllers`](https://github.com/Herepiggypiggypiggy/kopercad/tree/main/addons/controllers)
in the KoperCAD repository (`scripts/build-controllers-addon.sh`). Engine: `novo-controller`.
