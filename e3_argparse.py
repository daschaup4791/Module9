# import argparse
from argparse import ArgumentParser

parser = ArgumentParser(description="This is a simple program to demonstrate the use of argparse module.")

# add positional arguments
parser.add_argument("name", help="Name of the user.")

# add optional arguments (sometimes called flags, non-positional arguments)
parser.add_argument("-a", "--age", "-b", help="Age of the user.", type=int, required=True)
parser.add_argument("-c", "--count", help="Count of something", type=int, default=1)
parser.add_argument("-v", "--verbose", help="Enable verbose mode.", action="store_true")
parser.add_argument("-f", "--friends", help="Give the user a friend", action="append")
parser.add_argument("-o", "--operation", help="Operation to perform", choices=["add", "subtract", "multiply", "divide"])

args = parser.parse_args()

print(f'Hello {args.name}! You are {args.age} years old. The count is {args.count}.')
print(args)
if (args.verbose):
  print("Verbose mode is on.")