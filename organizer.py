import os
import shutil

SOURCE_FOLDER = "files"

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Documents": [".docx", ".doc", ".txt"],
}


def organize_files():
    counts = {
        "Images": 0,
        "PDFs": 0,
        "Videos": 0,
        "Music": 0,
        "Documents": 0,
        "Others": 0,
    }

    for filename in os.listdir(SOURCE_FOLDER):

        file_path = os.path.join(
            SOURCE_FOLDER,
            filename
        )

        # Folders ko ignore karo
        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(
            filename
        )[1].lower()

        destination_folder = "Others"

        # Extension check
        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                destination_folder = folder
                break

        # Folder automatically create hoga
        destination_path_folder = os.path.join(
            SOURCE_FOLDER,
            destination_folder
        )

        os.makedirs(
            destination_path_folder,
            exist_ok=True
        )

        # File ka final path
        destination_path = os.path.join(
            destination_path_folder,
            filename
        )

        # File move
        shutil.move(
            file_path,
            destination_path
        )

        counts[destination_folder] += 1

        print(
            f"Moved: {filename} → {destination_folder}"
        )

    # Summary
    print("\n" + "=" * 40)
    print("       FILE ORGANIZATION REPORT")
    print("=" * 40)

    total = 0

    for folder, count in counts.items():
        print(f"{folder}: {count}")
        total += count

    print("-" * 40)
    print(f"Total files organized: {total}")
    print("=" * 40)


organize_files()