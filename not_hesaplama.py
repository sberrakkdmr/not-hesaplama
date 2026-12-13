
while True:
    try:
        adet = int(input("Kaç sınavın var? "))
        if adet > 0:
            break
        print("En az 1 sınav olmalı.")
    except ValueError:
        print("Lütfen tam sayı gir.")

# while: Her not 0-100 arasında olana kadar tekrar sor
notlar = []
while len(notlar) < adet:
    try:
        not_ = float(input(f"{len(notlar) + 1}. sınav notu: "))
        if 0 <= not_ <= 100:
            notlar.append(not_)
        else:
            print("Not 0 ile 100 arasında olmalı.")
    except ValueError:
        print("Lütfen sayı gir.")

# for: toplam, en yüksek ve en düşük notu bul
toplam = 0
en_yuksek = notlar[0]
en_dusuk = notlar[0]
for n in notlar:
    toplam += n
    if n > en_yuksek:
        en_yuksek = n
    if n < en_dusuk:
        en_dusuk = n

ortalama = toplam / adet

print("\n--- Sonuç ---")
print(f"Ortalama  : {ortalama:.1f}")
print(f"En yüksek : {en_yuksek}")
print(f"En düşük  : {en_dusuk}")
print("Durum     :", "Geçtin!" if ortalama >= 50 else "Kaldın")