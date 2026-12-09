import sys


def main():
  for filename in sys.argv[1:]:
    with open(filename, "r") as f:
      print(f.read(), end="")


if __name__ == "__main__":
  main()