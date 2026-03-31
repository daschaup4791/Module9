# import argparse
from argparse import ArgumentParser
import sys
import os

def help():
  script_name = os.path.basename(sys.argv[0])
  print(f"""
Usage: {script_name} [-h] -a AGE [-c COUNT] name

Options:
  -h, --help            show this help message and exit
  -a AGE, --age AGE     Age of the user.
  -c COUNT              Count of something
  name                  Name of the user.

Examples:
  {script_name} -a 20 -c 5 John
  {script_name} -a 30 Mary
""")
  exit()

if "--help" in sys.argv or "-h" in sys.argv:
  help()

parser = ArgumentParser(add_help=False)

# add positional arguments
parser.add_argument("name", help="Name of the user.")

# add optional arguments (sometimes called flags, non-positional arguments)
parser.add_argument("-a", "--age", help="Age of the user.", type=int, required=True)
parser.add_argument("-c", "--count", help="Count of something", type=int, default=1)

args = parser.parse_args()

if args.count <= 0:
  print("Count should be a positive integer.")
  help()

print(args)