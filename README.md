# protospace

3D models for hardware prototyping, with the scripts that produce and check them. 

The design files here are typically in a WIP state and not yet incorporated into larger or complete projects.

Contributions welcome!

## Contents

| Preview | Model | What it is |
| --- | --- | --- |
| **[`sonata/`](sonata/)** | | **Models of the Sonata One development board.** Besides the mesh below, the directory has STEP models of the bare PCB and of the board with its key parts only, a parts table, and the tools to rebuild them from the upstream KiCad project. |
| [<img src="sonata/sonata-one-model.png" width="220" alt="Render of the populated Sonata One board">](sonata/sonata-one-model.png) | **Populated board**<br>[`sonata-one-model.stl`](sonata/sonata-one-model.stl) | Mesh of the fully populated board, 125 × 80 mm. |
| **[`sonata/enclosure/`](sonata/enclosure/)** | | **A 3D-printable case for the Sonata One.** Besides the meshes below, the directory has a photo of the print and a STEP file of the base and lid together. |
| [<img src="sonata/enclosure/sonata-case-v0.3-base.png" width="220" alt="Render of the base of the Sonata One case">](sonata/enclosure/sonata-case-v0.3-base.png) | **Base, version 0.3**<br>[`sonata-case-v0.3-base.stl`](sonata/enclosure/sonata-case-v0.3-base.stl) | The base of the case, 128 × 83 × 17 mm. |
| [<img src="sonata/enclosure/sonata-case-v0.3-lid.png" width="220" alt="Render of the lid of the Sonata One case">](sonata/enclosure/sonata-case-v0.3-lid.png) | **Lid, version 0.3**<br>[`sonata-case-v0.3-lid.stl`](sonata/enclosure/sonata-case-v0.3-lid.stl) | The lid, 128 × 83 × 12 mm: an open hexagonal mesh with a window over the display. It snaps onto the base. |
| [<img src="sonata/enclosure/sonata-case-v0.1.png" width="220" alt="Render of version 0.1 of the Sonata One case">](sonata/enclosure/sonata-case-v0.1.png) | **Base, version 0.1**<br>[`sonata-case-v0.1.stl`](sonata/enclosure/sonata-case-v0.1.stl) | An earlier work in progress: a base alone, 128 × 83 × 15 mm. Not needed for version 0.3. |
| **[`rf/waveguide/`](rf/waveguide/)** | | **A gauge for rectangular waveguide.** |
| [<img src="rf/waveguide/wg-gauge-wr19-wr-51.png" width="220" alt="Render of the waveguide gauge">](rf/waveguide/wg-gauge-wr19-wr-51.png) | **Gauge, WR-19 to WR-51**<br>[`wg-gauge-wr19-wr-51.stl`](rf/waveguide/wg-gauge-wr19-wr-51.stl) | A plate 2.2 mm thick and 50 mm across with six tabs, marked 19, 22, 28, 34, 42 and 51 in raised numbers. Each tab is 0.1 mm narrower than the inside width of the rectangular waveguide of that WR size, from 4.675 mm for WR-19 to 12.854 mm for WR-51. |

The table is divided by directory, and each directory's README has the details.
Each STL file has a PNG preview of the same name beside it, drawn from the file by
[`tools/render-stl.py`](tools/render-stl.py). Click a preview for the full picture.

## License

Original work in this repository is under [CC BY 4.0](LICENSE). Each directory's
README names its upstream sources and any third-party material, which keep
their own terms.

The scripts have their own licenses: [`tools/`](tools/) is under the
[GNU General Public License, version 3](tools/LICENSE), and
[`sonata/tools/`](sonata/tools/) is under the [MIT License](sonata/tools/LICENSE).


## Working here

[`HANDOFF.md`](HANDOFF.md) has the current state and the open items.
[`AGENTS.md`](AGENTS.md) has the conventions for this repository, written for
coding agents and useful to people too.
