kelimeler = ["python","bilgisayar","yazılım","program","değişken"]
secim = int(input(f"0-{len(kelimeler) - 1 } arasında bir sayı seç: "))

kelime = kelimeler[secim].lower() #içindeki bütün harfleri küçük yaptı.
can = 6 
tahminler = []
yanlislar = []
print("\n ADAM ASMACA başlıyor")
print("Kural: 1 harf gir. Toplam 6 canın var. \n")

for hamle in range(20):
    gorunen = ""
    tamamlandi = True 
    for harf in kelime:
         if harf in tahminler:
             gorunen += harf + " "
         else:
             gorunen += "_ "
             tamamlandi = False
    print("Kelime: ", gorunen)
    print("Yanlışlar: "," ".join(yanlislar))
    print("Kalan Can: ", can)

    if tamamlandi:
        print("\n🎉 Tebrikler! Kelimeyi buldun:", kelime)
        break
    if can == 0:
        print("\n💀Can Bitti! Kaybettin! Doğru kelime:", kelime)
        break

    giris = input("Harf Tahmin et: ").lower().strip()

    if len(giris) != 1:
        print("Lütfen tek bir harf giriniz!")
        continue
    if giris in tahminler or giris in yanlislar:
        print("Bu harfi zaten girmişti \n")
        continue 

    if giris in kelime:
        tahminler.append(giris)
        print("✔ Doğru \n")
    else:
        yanlislar.append(giris)
        can -= 1
        print("❌ Yanlış \n")