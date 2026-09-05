import sys
import os
import shutil
from copystatic import copy_files_in_dir
from page_generator import generate_pages_recursive


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    working_directory = "./static"
    coped_directory = "./docs"

    if os.path.exists(coped_directory):
        shutil.rmtree(coped_directory)

    copy_files_in_dir(working_directory, coped_directory)

    generate_pages_recursive("./content", "./template.html", coped_directory, basepath)




if __name__ == "__main__":
    main()

