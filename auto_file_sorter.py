# Written by achyutap

import os
import shutil

# Ask user for the directory path whose files need to be organized
path = input("Give the path of file ")

# Dictionary mapping file extensions to folder names 
# You can add yr choiced maps to grow this too
file_type = {
    # extension : Folder name u want
    ".jpeg": "Images",
    ".png": "Images",
    ".jpg": "Images",
    ".py": "python",
    ".c": "C",
    ".xlsx": "Excel",
    ".xls": "Excel",
}

# Walk through the directory (including subfolders)
for current_path, dirs, files in os.walk(path):

    # Loop through each file in the current directory
    for file in files:

        # Split filename into name + extension
        name, extension = os.path.splitext(file)
        extension = extension.lower()  # Normalize extension

        # Check if this extension is in our dictionary
        folder = file_type.get(extension)

        # If the extension is known (mapped)
        if folder is not None:

            # Extract current folder name (last part of the path)
            parent_folder = current_path.rsplit('\\', 1)[-1]

            # Create target folder path: path + folder name
            folder_path = current_path + "\\" + folder

            # Avoid moving files into a folder they are already inside
            if parent_folder != folder:

                # Create the folder if it doesn't already exist
                os.makedirs(folder_path, exist_ok=True)

                # Move file into the respective folder
                shutil.move(current_path + "\\" + file, folder_path)
