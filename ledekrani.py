#m02u02l01
rakamlar = [
    ["###", "# #", "# #", "# #", "###"],  # 0
    ["  #", "  #", "  #", "  #", "  #"],  # 1
    ["###", "  #", "###", "#  ", "###"],  # 2
    ["###", "  #", "###", "  #", "###"],  # 3
    ["# #", "# #", "###", "  #", "  #"],  # 4
    ["###", "#  ", "###", "  #", "###"],  # 5
    ["###", "#  ", "###", "# #", "###"],  # 6
    ["###", "  #", "  #", "  #", "  #"],  # 7
    ["###", "# #", "###", "# #", "###"],  # 8
    ["###", "# #", "###", "  #", "###"]   # 9
]

sayi = input("Negatif olmayan bir tam sayı giriniz: ")

if not sayi.isdigit():
    print("Hatalı giriş! Lütfen negatif olmayan bir tam sayı giriniz.")

else:
    if len(sayi) > 7:
        print("En fazla 7 basamaklı sayı girebilirsiniz.")

    else:
        print("\nLED EKRAN:\n")

        for satir in range(5):

            for basamak in sayi:
                rakam = int(basamak)

                print(rakamlar[rakam][satir], end="   ")

            print()
