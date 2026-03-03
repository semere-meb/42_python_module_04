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
    print("=== CYBER ARCHIES - VAULT SECURITY SYSTEM ===\n")

    file_name_r = r"classified_data.txt"
    file_name_w = r"security_protocols.txt"

    print("Initializing secure vault access...")
    try:
        with open(file_name_r, "r") as file_r, open(file_name_w, "w") as file_w:
            print("Vault  connection established with failsafe protocols")

            print("\nSECURE EXTRACTION:")
            lines_r = get_lines(file_r.read())
            for line in lines_r:
                print(line)

            print("\nSECURE PRESERVATION:")
            lines_w = ["[CLASSIFIED] New security protocols archived"]
            for line in lines_w:
                file_w.write(line)
                print(line)
    except FileNotFoundError:
        print(f"ERROR: file '{file_name_r}' not found")
    finally:
        print("Vault automatically sealed upon completion")
        print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    main()
