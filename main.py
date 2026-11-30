from PIL import Image
import os

def sort_media(path):
    "Sorts media files in the path based on their type, and images based on their dimentions"
    f_names = []
    images_p = []
    images_l = []
    misc = []

    print("Start walk")
    for root, dir, files in os.walk(path):
        for names in files:
#            print(names)
            f_names.append(os.path.join(root, names))
    print("Finish walk");

    print(f"Starting sort of {len(f_names)} files");

    for i in range(len(f_names)):
        currFilePath = f_names[i]

        try:
            currImg = Image.open(currFilePath)
            image_l, image_h = currImg.size;
#            print(f'height: {image_h}, width: {image_l}')
        
            if (image_l > image_h):
                images_l.append(currFilePath)
            else:
                images_p.append(currFilePath)
        
            if(i % 100 == 0):
                print(i);
        
        except:
            misc.append(currFilePath)


    print(misc)

    l = open("landscapeImages.txt", "w");
    for file in images_l:
        l.write(file);
        l.write("\n");
    
    p = open("portraitImages.txt", "w");
    for file in images_p:
        p.write(file);
        p.write("\n");


if __name__ == "__main__":
    sort_media("/home/praiseoftheflesh/Downloads/Telegram Desktop/Belle Delphine's Archive 2023 by 0equals0/1. OnlyFans")
    #sort_media("./")