import sys

# Basic example for `python script.py input_file.txt --verbose`
if len(sys.argv) > 1:
    filename = sys.argv[1]  # First argument after the script name
    verbose = "--verbose" in sys.argv  # Check for the presence of `--verbose`

print("Filename:", filename)
print("Verbose mode:", verbose)
