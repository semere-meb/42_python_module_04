#! /usr/bin/env python3


def main() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")

    file_name = "new_discovery.txt"
    print(f"Initializing {file_name}")
    try:
        with open(file_name, "x") as file:
            print("Storage unit created successfully...\n")

            print("Inscribing preservation data...")
            raw_lines = [
                "New quantum algorithm discovered",
                "Efficiency increased by 37%",
                "Archived by Data Archivist trainee",
            ]

            i = 0
            while i < len(raw_lines):
                line = f"[ENTRY {i + 1:03}] {raw_lines[i]}\n"
                file.write(line)
                print(line, end="")
                i += 1

            print("\nData inscription complete. Storage unit sealed.")
            print(f"Archive {file_name} ready for long-term preservation")
    except FileExistsError:
        print("\nERROR: valult already exists")


if __name__ == "__main__":
    main()
