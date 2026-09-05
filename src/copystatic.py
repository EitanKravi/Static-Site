import os
import shutil

def copy_files_in_dir(dir_path: str, dst: str) -> None:
    # Get the directory path and the destination for copying to the content  of the directory
    files_dirs_to_copy = os.listdir(path=dir_path)

    if not os.path.exists(dst):
        os.mkdir(dst)

    for file_dir_name in files_dirs_to_copy:
        file_dir_path = os.path.join(dir_path, file_dir_name)
        des_file_path = os.path.join(dst, file_dir_name)

        if os.path.isfile(file_dir_path):
            shutil.copy(file_dir_path, des_file_path)

        else:
            copy_files_in_dir(file_dir_path, des_file_path)
