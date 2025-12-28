import os, math
from random import randint
from PIL import Image

reference_path = r""
main_path = r""

class Reference:
    def create_reference_list(self, reference_path):
        string_list = []
        img_list = os.listdir(reference_path)
        for img in img_list:
            if not img.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            pixel_coords = []
            pixel_samples = []
            img_size = None
            try:
                with Image.open(os.path.join(reference_path, img)) as opened_img:
                    img_size = opened_img.size
                    sizex, sizey = img_size

                    for i in range(10):
                        pixel = ()
                        accepted = False
                        while not accepted:
                            selected_pixelx, selected_pixely = self.select_pixel(sizex, sizey)
                            pixel = (selected_pixelx, selected_pixely)

                            if pixel not in pixel_coords:
                                accepted = True

                        rgb_data = opened_img.getpixel(pixel)
                        if type(rgb_data) != tuple:
                            rgb_data = (rgb_data,)
                        pixel_coords.append(pixel)
                        pixel_samples.append(rgb_data)

            except OSError:
                print(f"Error opening {img}")
                continue

            string_list.append((img, img_size, pixel_coords, pixel_samples))

        return string_list


        #    try:
        #        string_list.append(f"{img}" + " " + ",".join(f"{x}.{y}" for x, y in pixel_coords) + " " + ",".join(f"{r}.{g}.{b}" for r, g, b in pixel_samples))
        #    except ValueError:
        #        string_list.append(f"{img}" + " " + ",".join(f"{x}.{y}" for x, y in pixel_coords) + " " + ",".join(f"{s}.{r}.{g}.{b}" for s, r, g, b in pixel_samples))
        #    except TypeError:
        #        string_list.append(f"{img}" + " " + ",".join(f"{x}.{y}" for x, y in pixel_coords) + " " + ",".join(f"{black_white}" for black_white in pixel_samples))
        #
        #self.create_reference_file(string_list)
        #print("Reference file created")


    def create_reference_file(self, string_list):
        with open("reference.txt", "a") as txtfile:
            for strObj in string_list:
                txtfile.write(str(strObj))

    def select_pixel(self, sizex, sizey):
        new_sizex = math.floor(sizex / 4)
        new_sizey = math.floor(sizey / 4)
        selected_pixelx = randint(new_sizex, new_sizex * 3)
        selected_pixely = randint(new_sizey, new_sizey * 3)

        return selected_pixelx, selected_pixely

    def decode(self, data_tuple):
        data = dict()
        data["name"] = data_tuple[0]
        data["size"] = data_tuple[1]
        data["pixel"] = list()
        for i in range(10):
            container = (data_tuple[2][i], data_tuple[3][i])
            data["pixel"].append(container)

        return data



class Main:
    def checker(self, main_path, reference_path):
        img_list = os.listdir(main_path)
        reference = Reference()
        reference_list = Reference.create_reference_list(reference, reference_path)
        report = []
        count = 0

        for main_img in img_list:                                                #The photo in Photos
            if not main_img.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue


            with Image.open(os.path.join(main_path, main_img)) as opened_main_img:    #Checking each referencce
                for ref_img in reference_list:
                    ref_dict = Reference.decode(reference, ref_img)                #Reference data
                    if opened_main_img.size != ref_dict["size"]:        #Makes sure that the two images are same size (same resolution)
                        continue
                    found_copy_points = 0

                    ref_name = ref_dict["name"]
                    ref_pixel = ref_dict["pixel"]
                    for pixel in ref_pixel:                     #Checking each of the 10 pixels in ref_img
                        #if found_copy_points == 10:
                            #break

                        same_pixel_points = 0
                        ref_coord = pixel[0]                    # Ex. (234, 894)
                        ref_rgb = pixel[1]                      # Ex. (234, 87, 39)
                        main_rgb = opened_main_img.getpixel(ref_coord)      #RGB value
                        if type(main_rgb) != tuple:
                            main_rgb = (main_rgb,)
                        if len(main_rgb) != len(ref_rgb):                   #Checks whether the NUMBER of RGB values are the same
                            break
                        #for ref_rgb_value in ref_rgb:
                            #if not ref_rgb_value - 1 <= main_rgb[ref_rgb.index(ref_rgb_value)] <= main_rgb[ref_rgb.index(ref_rgb_value)] + 1:
                                #continue
                            #same_pixel_points += 1

                        if ref_rgb == main_rgb:
                            found_copy_points += 1

                        #if same_pixel_points == len(main_rgb):
                            #found_copy_points += 1

                    #if found_copy_points < 4:
                        #continue
                    if found_copy_points >= 8:
                        count += 1
                        report.append(f"Image found. {found_copy_points} points. Main: {main_img} and Reference: {ref_name} in file {reference_path}. ")
                    #elif found_copy_points >= 4:
                        #report.append(f"Similar Image found. {found_copy_points} points. Main: {main_img} and Reference: {ref_name} in file {reference_path}. ")
        print(f"/////////////////////////////////////////{count}//////////////////////////////////////////////////////")

        print("Scan done.")
        if report:
            self.printer(report)

    def printer(self, listObj):
        for report in listObj:
            print(report)
            print("\n")




main = Main()
main.checker(main_path, reference_path)






        #with open("reference.txt", "r") as txtfile:
        #    for img in img_list:
        #        if not img.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        #            continue



#reference = Reference()
#reference.create_reference_list(reference_path)
#reference.decode(('-0948tiur.jpg', [(917, 978), (826, 455), (990, 1885), (947, 630), (262, 434), (588, 1876), (1126, 134), (348, 866), (1079, 1879), (344, 999)], [(243, 219, 207), (217, 208, 209), (227, 189, 180), (237, 239, 251), (77, 124, 88), (244, 216, 204), (42, 58, 47), (234, 204, 193), (162, 224, 89), (201, 202, 207)]))
#reference.create_reference_list(reference_path)
