INPUT_FILE = "preproinsulin-seq-clean.txt"

# file name, first amino acid, last amino acid, expected length
PARTS = [
    ("lsinsulin-seq-clean.txt", 1, 24, 24),
    ("binsulin-seq-clean.txt", 25, 54, 30),
    ("cinsulin-seq-clean.txt", 55, 89, 35),
    ("ainsulin-seq-clean.txt", 90, 110, 21),
]

# Read the clean sequence
with open(INPUT_FILE) as file:
    sequence = file.read().strip()

if len(sequence) != 110:
    raise SystemExit(f"ERROR: expected 110 characters, found {len(sequence)}.")

for name, first, last, expected in PARTS:
    # Python counts from 0, so subtract 1 from the first position
    part = sequence[first - 1:last]

    with open(name, "w") as file:
        file.write(part)

    # Read the file again to verify what was saved
    with open(name) as file:
        saved = file.read()

    status = "OK" if len(saved) == expected else "ERROR"
    print(f"{status}: {name} ({first}-{last}) has {len(saved)} characters: {saved}")