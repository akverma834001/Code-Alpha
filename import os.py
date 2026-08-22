import os
import shutil

def organize_jpg_files(source_folder, destination_folder):
    """
    Finds all .jpg and .jpeg files in source_folder and moves them to destination_folder.
    """
    # Check if the source directory exists
    if not os.path.exists(source_folder):
        print(f"\n[!] Error: Source directory '{source_folder}' does not exist.")
        return

    # Automatically create the destination folder if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)

    moved_files = 0

    print(f"\nScanning: {source_folder}")
    print(f"Target:   {destination_folder}\n")

    # Iterate over items in the source folder
    for filename in os.listdir(source_folder):
        source_path = os.path.join(source_folder, filename)

        # Check if it's a file and ends with .jpg or .jpeg
        if os.path.isfile(source_path) and filename.lower().endswith((".jpg", ".jpeg")):
            destination_path = os.path.join(destination_folder, filename)
            
            # Move the file
            shutil.move(source_path, destination_path)
            print(f"[✓] Moved: {filename}")
            moved_files += 1

    print("\n" + "=" * 40)
    print(f"Done! Total .jpg files moved: {moved_files}")
    print("=" * 40)

if __name__ == "__main__":
    print("=" * 40)
    print("       TASK 3: JPG FILE ORGANIZER       ")
    print("=" * 40)
    print("Tip: Press [Enter] on prompts to use default settings.\n")

    # Prompt user for source path (defaults to current directory in VS Code)
    user_src = input("Enter source folder path (or press Enter for current folder): ").strip()
    source_dir = user_src if user_src else os.getcwd()

    # Prompt user for destination path (defaults to 'Organized_JPGs' inside the source folder)
    user_dest = input("Enter destination folder name (or press Enter for 'Organized_JPGs'): ").strip()
    dest_dir = os.path.join(source_dir, user_dest) if user_dest else os.path.join(source_dir, "Organized_JPGs")

    organize_jpg_files(source_dir, dest_dir)