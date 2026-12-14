# JPET Positron Scanner Simulation

This directory contains a GATE/OpenGATE simulation for a positron source and
selectable JPET scanner geometries. The main entry point is
[`single_scanner.py`](./single_scanner.py).

## What the simulation does

`single_scanner.py` builds and runs a Geant4 simulation with:

- Three configurable scanner geometries:
  - `1`: brain scanner
  - `2`: 60 cm layered scanner
  - `3`: 33 cm layered scanner
- One or more scanners in the same simulation
- A 2000 x 2000 x 2000 mm world
- A positron source with 1 keV kinetic energy
- `G4EmLivermorePolarizedPhysics`
- Positron polarization and quantum-entanglement settings
- Digitizer hit and single collection actors for each detector layer
- A 15-second run interval
- Two simulation threads

The output is a ROOT file containing hit and singles data. The simulation also
requests `simulation_statistics.txt`.

In non-visualization runs, the source activity is 1 MBq. Visualization runs use
10 events instead of activity-based production. Repeated sensitive cells are
collapsed to a bounding envelope during visualization by default; the script
uses full cell repetition for simulation runs.

## Prerequisites

Install Python and the GATE/OpenGATE dependencies required by your system. The
script imports `opengate`, so OpenGATE must be installed and available in the
Python environment used to run it.

The repository-level Python analysis dependencies can be installed with:

```bash
python3 -m pip install -r requirements.txt
```

`requirements.txt` contains NumPy, Uproot, PyArrow, Pandas, and Matplotlib.
Install OpenGATE separately if it is not already available.

The following files must remain beside `single_scanner.py`:

- `GateMaterials.db`
- `single_scanner.py`

## Run the simulation

Run the script from this directory or provide the full script path:

```bash
cd /home/ritesh/opengate/Layer_33/positron

python3 single_scanner.py <scanner> <output.root> [vis]
```

The `<scanner>` argument accepts:

- `1`
- `2`
- `3`
- `1+2`
- `1+3`
- `2+3`
- `1+2+3`

Add `vis` as the optional third argument to enable VRML visualization.

### Examples

Run the 33 cm scanner geometry:

```bash
python3 single_scanner.py 3 output_33cm.root
```

Run both the brain and 33 cm scanner geometries:

```bash
python3 single_scanner.py 1+3 output_combined.root
```

Run the 33 cm geometry with visualization:

```bash
python3 single_scanner.py 3 output_33cm_vis.root vis
```

The output filename must end in `.root`. The parent directory is created
automatically when needed.

## Configuring the simulation

Scanner dimensions and detector layout are stored in the `SCANNERS`
dictionary near the top of `single_scanner.py`.

The following module constants are particularly useful:

```python
SHOW
VISUALIZATION_DETAIL
WRITE_HITS
```

- `SHOW` enables or disables scanner boundaries, modules, crystals, and
  individual layer groups.
- `VISUALIZATION_DETAIL` can be `"envelope"` or `"full"`.
- `WRITE_HITS` controls whether hit collection output is written.

Simulation behavior controlled by `main()` includes source activity, source
energy, particle type, physics list, thread count, and run timing.

## Output

For each detector layer, the script creates:

- A `DigitizerHitsCollectionActor`, named `Hits_<layer name>`
- A `DigitizerAdderActor`, named `Singles_<layer name>`

Hit records include event, run, thread, track, parent, position, energy, time,
direction, and volume information. Singles are grouped by layer using
`EnergyWinnerPosition`.

The script writes the configured ROOT output to the directory containing the
output path. Run-time statistics are also requested with the filename
`simulation_statistics.txt`.

## Git usage

This directory is inside the `GATE` Git repository and uses the remote
`git@github.com:v4ritesh/GATE.git`.

Check repository state:

```bash
git status
```

Create and switch to a feature branch:

```bash
git switch -c feature/my-change
```

Stage the README or simulation changes:

```bash
git add README.md single_scanner.py
```

Review the staged changes:

```bash
git diff --cached
```

Commit the changes:

```bash
git commit -m "Update scanner simulation documentation"
```

Push the branch:

```bash
git push -u origin feature/my-change
```

Update the current branch from the remote:

```bash
git pull --ff-only
```

Avoid committing generated files unless they are intentionally part of the
project. Common generated artifacts in this directory include ROOT files,
analysis notebooks, Parquet outputs, and `simulation_statistics.txt`.
