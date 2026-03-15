from library import Library
from data_hand_lib import kitob_saqlash, show_k, olib_tashlash
from datetime import date
from analitcs import show_chart
print("1.Kitob qushish: ")
print("2.Kitoblarni kursatish")
print("3.Kitoblarni olib tashlash")
print("4.Umumiy xarajatlar")
print("5.Show chart")
tanlov=input("tanlang: ")
if tanlov=="1":
    title=input("Kitob nomini kiriting: ")
    author=input("Kitob muallifini kiriting: ")
    year=input("Kitob yozilgan yilni kiriting: ")
    library=Library(title,author,year)
    kitob_saqlash(library)
elif tanlov=="2":
    show_k()
elif tanlov=="3":
    title=input("olib tashlamoqchi bulganizni nomi: ")
    olib_tashlash(title)
elif tanlov=="5":
    show_chart()