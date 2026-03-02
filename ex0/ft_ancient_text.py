#! /usr/bin/env python3


def get_lines(s: str) -> list:
    res = []

    line = ""
    for char in s:
        if char == "\n":
            res += [line]
            line = ""
        else:
            line += char

    if line:
        res += [line]
    return res


def main() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")

    file_name = r"attachements/ancient_fragment.txt"

    print(f"Accessing Storage vault: {file_name}")
    try:
        with open(file_name, "r") as file:
            print("Connection established...")

            content = file.read()
            if content != "":
                print("\nRECOVERED DATA:")

                lines = get_lines(content)
                for line in lines:
                    print(line)

        print("\nData recovery complete. Storage unit disconnected")
    except FileNotFoundError:
        print("\nERROR: Storage vault not found")


if __name__ == "__main__":
    main()
