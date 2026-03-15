import csv
import os
def kitob_saqlash(library):
    file_bor=os.path.isfile("library.csv")

    with open("library.csv", "a", newline="" ) as file:
        yozuvchi=csv.writer(file)

        if not file_bor:
            yozuvchi.writerow(['title',"author","year"])

   
        yozuvchi.writerow([library.title, library.author, library.year])
def show_k():
    with open("library.csv","r") as file:
        kursat=csv.reader(file)
        for row in kursat:
            print(row)

def olib_tashlash(title):
    rows=[]

    with open("library.csv", "r") as file:
        olib_tashla=csv.reader(file)
        for row in olib_tashla:
            if row[0] != title:
                rows.append(row) 
    with open("library.csv", "w", newline="") as f:
        yozuvchi =csv.writer(f)
        yozuvchi.writerows(rows)
        
    print("kitob olib tashlandi")  
