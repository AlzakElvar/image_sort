import shutil

def copy():
    l_files = open("./landscapeImages.txt").readlines();
    p_files = open("./portraitImages.txt").readlines();
    print("Starting landscapes");

    for file in l_files:
        shutil.copy(file.strip(), "./landscapes")

    print("Finished landscapes, starting portraits")

    for file in p_files:
        shutil.copy(file.strip(), "./portraits")

    print("Finished portraits")


if __name__ == "__main__":
    copy();