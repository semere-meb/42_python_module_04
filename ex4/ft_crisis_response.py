#! /usr/bin/env python3


def secure_access(file_name: str) -> None:
    data = ""
    try:
        with open(file_name, "r") as file:
            data = file.read()
    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    else:
        if "[CLASSIFIED]" in data:
            print(f"CRISIS ALERT: Attempting access to '{file_name}'")
            print("RESPONSE: Security protocols deny access")
            print("STATUS: Crisis handled, security maintained")
        else:
            print(f"ROUTINE ACCESS: Attempting access to '{file_name}'")
            print(f"SUCCESS: Archives recovered - {data}")
            print("STATUS: Normal operations resumed")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    secure_access(r"lost_archive.txt")
    print()
    secure_access(r"classified_data.txt")
    print()
    secure_access(r"standard_archive.txt")
    print()

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
