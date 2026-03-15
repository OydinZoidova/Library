import csv
import numpy as np
#import pandas as pd  
import matplotlib.pyplot as plt  

def qiymatni_yuklash():
    years=[]
    titles=[]
    with open("library.csv", "r") as file:
        oquvchi=csv.reader(file)
        next(oquvchi)
        for row in oquvchi:
            titles.append(row[0])
            years.append(int(row[2]))
    return titles, np.array(years)
                         
      
def show_chart():
    years, titles=qiymatni_yuklash()
    plt.bar(years, titles)
    plt.xlabel("Kitob nomlari ")
    plt.ylabel("Yozilgan yili")
    plt.title("Kitoblar charti ")
    plt.show()



# df = pd.read_csv("library.csv")
# df.columns = df.columns.str.strip()
# df["title"] = df["author"] + df["year"] 
# eng_avval = df.loc[df["year"].idxmax()]     
# #df.to_csv("kitob_updated.csv", index=False)  
# plt.bar(df["title"], df["year"])  

# plt.title("Umumiy kitoblar")

# plt.xlabel("kitob nomlari")   
# plt.ylabel("Yozilgan yili")  
# plt.show() 