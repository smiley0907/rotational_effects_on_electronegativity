
from pathlib import Path

geometry_dir = Path.home() / "Downloads" / "ethanol_torsions"

# Select only files with valid numerical angles
files = []

for f in geometry_dir.glob("ethanol_*.xyz"):

    suffix = f.stem.replace("ethanol_", "")

    if suffix.isdigit():
        angle = int(suffix)

        if 0 <= angle <= 330 and angle % 30 == 0:
            files.append((angle, f))

files.sort(key=lambda x: x[0])

print("Total rotational geometries:", len(files))

for angle, f in files:
    print(angle, f.name)

assert len(files) == 12, "Expected exactly 12 geometries"

# Use this list in the next calculation
