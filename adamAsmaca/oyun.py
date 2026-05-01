import random

kelimeler = ["python", "bilgisayar", "oyun", "program", "yazilim"]
kelime = random.choice(kelimeler)

tahmin_edilen = ["_"] * len(kelime)
can = 6
kullanilan_harfler = []

print("🎯 Adam Asmaca Oyununa Hoş Geldin!")
print("Kelime:", " ".join(tahmin_edilen))

while can > 0 and "_" in tahmin_edilen:
    print("\nKalan can:", can)
    print("Kullanılan harfler:", ", ".join(kullanilan_harfler))

    harf = input("Bir harf gir: ").lower()

    if len(harf) != 1 or not harf.isalpha():
        print("⚠️ Lütfen tek bir harf gir!")
        continue

    if harf in kullanilan_harfler:
        print("⚠️ Bu harfi zaten denedin!")
        continue

    kullanilan_harfler.append(harf)

    if harf in kelime:
        print("✅ Doğru tahmin!")
        for i in range(len(kelime)):
            if kelime[i] == harf:
                tahmin_edilen[i] = harf
    else:
        print("❌ Yanlış tahmin!")
        can -= 1

    print("Kelime:", " ".join(tahmin_edilen))

if "_" not in tahmin_edilen:
    print("\n🎉 Tebrikler! Kelimeyi buldun:", kelime)
else:
    print("\n💀 Kaybettin! Doğru kelime:", kelime)
