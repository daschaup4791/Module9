# import argparse
import os
from argparse import ArgumentParser, ArgumentTypeError

parser = ArgumentParser(description="This is a simple program to demonstrate the use of argparse module.")

# add positional arguments
def valid_file_path(value):
  if not os.path.isfile(value):
    raise ArgumentTypeError(f"{value} is not a valid file path.")
  return value

parser.add_argument("file", type=valid_file_path, help="A file path")

# add optional arguments (sometimes called flags, non-positional arguments)
def valid_positive_int(value):
  try:
    ivalue = int(value)
    if ivalue <= 0:
      raise ArgumentTypeError(f"{value} is not a positive integer.")
    return ivalue
  except ValueError:
    raise ArgumentTypeError(f"{value} is not an integer.")

parser.add_argument("-c", "--count", help="The count of stuff", type=valid_positive_int)

group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("-v", "--verbose", help="Enable verbose mode.", action="store_true")
group.add_argument("-q", "--quiet", help="Enable quiet mode.", action="store_true")

group2 = parser.add_argument_group(title="Operations", prefix_chars="/", description="Choose an operation to perform. Only one operation can be performed at a time.")
ex_group2 = group2.add_mutually_exclusive_group()
ex_group2.add_argument("/a", "/add",  help="Add two numbers", action="store_true")
ex_group2.add_argument("/s", "/subtract", help="Subtract two numbers", action="store_true")
ex_group2.add_argument("/m", "/multiply", help="Multiply two numbers", action="store_true")
ex_group2.add_argument("/d", "/divide", help="Divide two numbers", action="store_true")

group3 = parser.add_argument_group(title="Numbers", description="Provide two numbers to perform the operation on.")
group3.add_argument("num1", type=int, help="First number")
group3.add_argument("num2", type=int, help="Second number")

args = parser.parse_args()

print(args)