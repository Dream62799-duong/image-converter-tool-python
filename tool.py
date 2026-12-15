import os
import shutil
import subprocess

# List of common input image file extensions
SUPPORTED_INPUT_EXTS = (
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".bmp",
    ".tiff",
    ".tif",
    ".gif",
    ".ico",
    ".avif",
)

# List of supported output formats
OUTPUT_FORMATS = ["png", "jpg", "webp", "bmp", "tiff", "ico", "avif"]


def check_ffmpeg():
    """Check whether FFmpeg is already in the Windows environment variables."""
    if shutil.which("ffmpeg") is None:
        print(
            "[ERROR] FFmpeg not found on the system! Please install FFmpeg and add it to your Windows PATH."
        )
        return False
    return True


def main():
    if not check_ffmpeg():
        input("Press Enter to exit...")
        return

    # 1. Prompt for the path to the folder containing images
    while True:
        input_dir = (
            input("Enter the path to the folder containing the images: ").strip().strip('"').strip("'")
        )
        if os.path.isdir(input_dir):
            break
        print("The path does not exist or is not a directory. Please try again!\n")

    # 2. Scan and index image files
    image_files = [
        f
        for f in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, f))
        and f.lower().endswith(SUPPORTED_INPUT_EXTS)
    ]

    if not image_files:
        print("No common image files found in this directory.")
        input("Press Enter to exit...")
        return

    print("\nFound image files:")
    for idx, file_name in enumerate(image_files, start=1):
        print(f"[{idx}] {file_name}")

    # 3. Select images to format/convert
    while True:
        choice_str = input(
            "\nSelect images to convert (enter numbers; for multiple images, separate them with commas, e.g., 1,2,3): "
        ).strip()
        try:
            selected_indices = [
                int(x.strip()) for x in choice_str.split(",") if x.strip()
            ]
            if not selected_indices:
                raise ValueError
            if all(1 <= idx <= len(image_files) for idx in selected_indices):
                # Remove duplicates while preserving the original selection order
                selected_indices = list(dict.fromkeys(selected_indices))
                break
            else:
                print(
                    f"Please enter numbers only within the range from 1 to {len(image_files)}."
                )
        except ValueError:
            print("Invalid input format. Please enter numbers (e.g., 1 or 1,2,3).")

    selected_files = [image_files[idx - 1] for idx in selected_indices]

    # 4. Select output format
    print("\nSupported formats:")
    for idx, fmt in enumerate(OUTPUT_FORMATS, start=1):
        print(f"[{idx}] {fmt}")

    while True:
        fmt_choice = input("\nSelect the target format number: ").strip()
        try:
            fmt_idx = int(fmt_choice)
            if 1 <= fmt_idx <= len(OUTPUT_FORMATS):
                target_ext = OUTPUT_FORMATS[fmt_idx - 1]
                break
            else:
                print(f"Please enter a number from 1 to {len(OUTPUT_FORMATS)}.")
        except ValueError:
            print("Please enter a valid number.")

    # 5. Prompt for the output directory path
    output_dir = (
        input(
            "\nEnter the output folder path (press Enter to save in the source folder): "
        )
        .strip()
        .strip('"')
        .strip("'")
    )

    if not output_dir:
        output_dir = input_dir
    else:
        # Automatically create the directory if the user-provided path does not exist
        os.makedirs(output_dir, exist_ok=True)

    # 6. Execute FFmpeg command
    print("\nConverting images...\n")
    for file_name in selected_files:
        input_path = os.path.join(input_dir, file_name)
        base_name = os.path.splitext(file_name)[0]
        output_file_name = f"{base_name}.{target_ext}"
        output_path = os.path.join(output_dir, output_file_name)

        # Avoid FFmpeg error when trying to overwrite the source file directly (same name and same format)
        if os.path.abspath(input_path) == os.path.abspath(output_path):
            output_file_name = f"{base_name}_converted.{target_ext}"
            output_path = os.path.join(output_dir, output_file_name)

        # FFmpeg command: -y (auto-overwrite), -hide_banner -loglevel error (suppress extra logs, show errors only)
        cmd = [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            input_path,
            output_path,
        ]

        result = subprocess.run(cmd)
        if result.returncode == 0:
            print(f"[OK] {file_name} -> {output_file_name}")
        else:
            print(f"[ERROR] Failed to convert {file_name}")

    print(f"\nDone! All images have been saved to: {output_dir}")
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()