import re

INPUT_FILE = "preproinsulin-seq.txt"
OUTPUT_FILE = "preproinsulin-seq-clean.txt"
EXPECTED_LENGTH = 110

# Read the original file
with open(INPUT_FILE) as file:
    data = file.read()

# Remove the word ORIGIN, numbers, the two slashes, spaces and line breaks
clean = re.sub(r"ORIGIN|\d+|//|\s+", "", data)

# Save the clean sequence in a new file
with open(OUTPUT_FILE, "w") as file:
    file.write(clean)

# Confirm that only lowercase letters are left and that there are 110
print("Clean sequence:", clean)
print("Length:", len(clean))

if re.fullmatch(r"[a-z]+", clean) and len(clean) == EXPECTED_LENGTH:
    print("OK: the sequence has 110 characters.")
else:
    print("ERROR: the sequence is not correct. Check the input file.")