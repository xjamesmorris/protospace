# protospace

3D models for hardware prototyping, with the scripts that produce and check them. 

The design files here are typically in a WIP state and not yet incorporated into larger or complete projects.

Contributions welcome!

## Contents

<table>
  <tr><th colspan="3" align="left">Preview</th><th align="left">Model</th><th align="left">What it is</th></tr>
  <tr><td colspan="5"><b><a href="sonata/"><code>sonata/</code></a></b><br>Models of the Sonata One development board. Besides the mesh below, the directory has STEP models of the bare PCB and of the board with its key parts only, a parts table, and the tools to rebuild them from the upstream KiCad project.</td></tr>
  <tr><td></td>
    <td colspan="2"><a href="sonata/sonata-one-model.png"><img src="sonata/sonata-one-model.png" width="200" alt="Render of the populated Sonata One board"></a></td>
    <td width="170"><b>Populated board</b><br><a href="sonata/sonata-one-model.stl"><code>sonata-one-model.stl</code></a></td>
    <td>Mesh of the fully populated board, 125 × 80 mm.</td>
  </tr>
  <tr><td></td><td colspan="4"><b><a href="sonata/enclosure/"><code>enclosure/</code></a></b><br>A 3D-printable case for the Sonata One. Besides the meshes below, the directory has a photo of the print and a STEP file of the base and lid together.</td></tr>
  <tr><td></td><td></td>
    <td width="200"><a href="sonata/enclosure/sonata-case-v0.3-base.png"><img src="sonata/enclosure/sonata-case-v0.3-base.png" width="200" alt="Render of the base of the Sonata One case"></a></td>
    <td width="170"><b>Base, version 0.3</b><br><a href="sonata/enclosure/sonata-case-v0.3-base.stl"><code>sonata-case-v0.3-base.stl</code></a></td>
    <td>The base of the case, 128 × 83 × 17 mm.</td>
  </tr>
  <tr><td></td><td></td>
    <td width="200"><a href="sonata/enclosure/sonata-case-v0.3-lid.png"><img src="sonata/enclosure/sonata-case-v0.3-lid.png" width="200" alt="Render of the lid of the Sonata One case"></a></td>
    <td width="170"><b>Lid, version 0.3</b><br><a href="sonata/enclosure/sonata-case-v0.3-lid.stl"><code>sonata-case-v0.3-lid.stl</code></a></td>
    <td>The lid, 128 × 83 × 12 mm: an open hexagonal mesh with a window over the display. It snaps onto the base.</td>
  </tr>
  <tr><td></td><td></td>
    <td width="200"><a href="sonata/enclosure/sonata-case-v0.1.png"><img src="sonata/enclosure/sonata-case-v0.1.png" width="200" alt="Render of version 0.1 of the Sonata One case"></a></td>
    <td width="170"><b>Base, version 0.1</b><br><a href="sonata/enclosure/sonata-case-v0.1.stl"><code>sonata-case-v0.1.stl</code></a></td>
    <td>An earlier work in progress: a base alone, 128 × 83 × 15 mm. Not needed for version 0.3.</td>
  </tr>
  <tr><td colspan="5"><b><a href="rf/"><code>rf/</code></a></b><br>Radio-frequency hardware.</td></tr>
  <tr><td></td><td colspan="4"><b><a href="rf/waveguide/"><code>waveguide/</code></a></b><br>A gauge for rectangular waveguide.</td></tr>
  <tr><td></td><td></td>
    <td width="200"><a href="rf/waveguide/wg-gauge-wr19-wr-51.png"><img src="rf/waveguide/wg-gauge-wr19-wr-51.png" width="200" alt="Render of the waveguide gauge"></a></td>
    <td width="170"><b>Gauge, WR-19 to WR-51</b><br><a href="rf/waveguide/wg-gauge-wr19-wr-51.stl"><code>wg-gauge-wr19-wr-51.stl</code></a></td>
    <td>A plate 2.2 mm thick and 50 mm across with six tabs, marked 19, 22, 28, 34, 42 and 51 in raised numbers. Each tab is 0.1 mm narrower than the inside width of the rectangular waveguide of that WR size, from 4.675 mm for WR-19 to 12.854 mm for WR-51.</td>
  </tr>
</table>

The table is indented by directory, and each directory's README has the details.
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
