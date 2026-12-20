import os
import shutil

# Step 1: Get project folder path
base_folder = os.path.dirname(os.path.abspath(__file__))

# Step 2: Source and destination folders
source_folder = os.path.join(base_folder, "source_images")
destination_folder = os.path.join(base_folder, "new_images")

# Step 3: Check source folder
if not os.path.exists(source_folder):
    print("Source folder not found!")

else:

    # Step 4: Create destination folder
    os.makedirs(destination_folder, exist_ok=True)

    # Step 5: Get files
    files = os.listdir(source_folder)

    moved_count = 0

    # Step 6: Move JPG files
    for file in files:

        if file.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            if os.path.isfile(source_path):
                shutil.move(source_path, destination_path)

                print("Moved:", file)
                moved_count += 1

    # Step 7: Display result
    print("\n===== AUTOMATION COMPLETED =====")
    print("Total JPG files moved:", moved_count)
    print("Thank you!")