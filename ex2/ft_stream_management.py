#! /bin/usr/env python3


import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    print("Input Stream active. Enter archivist ID: ", end="", file=sys.stdout)
    name = input("")
    print("Input Stream active. Enter status report: ",
          end="", file=sys.stdout)
    status = input("")

    print(f"\n[STANDARD] Archive status from {name}: {status}",
          file=sys.stdout)
    print("[ALERT] System diagnostic: Communication channels verified",
          file=sys.stderr)
    print("[STANDARD] Data transmission complete", file=sys.stdout)

    print("\nThree-channel communication test successfull.")


if __name__ == "__main__":
    main()
