

dict2={"ism":"saidakaml","familiya":"sobitxojayev","a'lochimi":true}
dict2[yosh]=13 
dict2[fani]=matematika 
dict2[ustozi]=Azizbek 
dict2[maktab soni]=6
dict2["ortogi"]=Salohiddin


kalit = input("Kalit kiriting: ")
qiymat = talaba.get(kalit, "Bunday kalit mavjud emas!")
print("Qiymat:", qiymat)

ochir_kalit = input("O‘chirmoqchi bo‘lgan kalitni kiriting: ")
ochirilgan = talaba.pop(ochir_kalit, "Bunday kalit yo‘q!")
print("O‘chirilgan element:", ochirilgan)

print("\nBarcha kalitlar:", talaba.keys())
print("Barcha qiymatlar:", talaba.values())

print("\nDictionarydagi barcha elementlar:")
for kalit, qiymat in talaba.items():
    print(f"{kalit} → {qiymat}")
