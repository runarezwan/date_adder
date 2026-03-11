import os
from datetime import datetime

def add_date_to_filenames(directory):
    """
    Adds today's date (YYYY-MM-DD) to the beginning of every filename in a folder.
    """
    today = datetime.now().strftime('%Y-%m-%d')
    
    if not os.path.exists(directory):
        print(f"Directory '{directory}' not found.")
        return

    # Filter out directories and files that already start with today's date
    files = [f for f in os.listdir(directory) 
             if os.path.isfile(os.path.join(directory, f)) 
             and not f.startswith(today)]

    if not files:
        print("No files found to rename or files already updated.")
        return

    for filename in files:
        new_name = f"{today}_{filename}"
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_name)
        
        try:
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")
        except Exception as e:
            print(f"Error renaming {filename}: {e}")

if __name__ == "__main__":
    # You can change 'Test_data' to '.' for current directory or any other path
    target_folder = "."
    add_date_to_filenames(target_folder)
