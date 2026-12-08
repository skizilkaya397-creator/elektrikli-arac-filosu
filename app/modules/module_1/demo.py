from .implementations import ElektrikliAraba,ElektrikliVan,ElektrikliMinibus,AracServisi
from .repository import AracRepository
from .base import AracTemel

nesneler=[ElektrikliAraba(1, "19ABC123", "Tesla Model 3",75, 90, "kullanılabilir", 0.15, 5), 
        ElektrikliVan(2, "19DEF456", "Ford E-Transit",68, 65, "seferde", 0.22, 1200),
        ElektrikliMinibus(3, "19GHI789", "Mercedes eSprinter",90, 80, "kullanılabilir", 0.20, 16)]
arac_repository = AracRepository()
arac_servisi = AracServisi(arac_repository)

for nesne in nesneler:
    print(f"arac eklendi mi: {arac_servisi.yeni_arac_ekle(nesne)}")

for arac in arac_repository.tum_araclari_getir():
    print(f"arac bilgisi: {arac.arac_bilgisi()}")

for arac in arac_repository.tum_araclari_getir():
    print(f"arac menzil: {arac.menzil_hesapla()}")

for durum in AracTemel.durumlar_listesi():
    for arac in arac_servisi.duruma_gore_arac_getir(durum):
        print(f"{durum} durumundaki arac: {arac.arac_bilgisi()}")

arac_turleri=[ElektrikliAraba,ElektrikliVan,ElektrikliMinibus]
for tur in arac_turleri:
    for arac in arac_servisi.arac_turune_gore_getir(tur):
        print(f"{tur.__name__} türündeki arac: {arac.arac_bilgisi()}")

esik_değer=int(input("bir batarya seviyesi için eşik değer giriniz: "))
dusuk_bataryali_araclar = arac_servisi.dusuk_bataryali_araclari_getir(esik_değer)
if dusuk_bataryali_araclar==False:
    print(f"{esik_değer} batarya eşik değeri geçersiz")
elif  not dusuk_bataryali_araclar:
        print(f"{esik_değer} eşik değeri altında arac bulunamadı")
else:
    for arac in dusuk_bataryali_araclar:   
        print(f"%{esik_değer} batarya seviyesi altındaki arac: {arac.arac_bilgisi()}")

for nesne in nesneler:
    arac=arac_servisi.plakaya_gore_arac_getir(nesne.plaka)
    if arac is not None:
        print(f"{arac.plaka} plakalı arac: {arac.arac_bilgisi()}")
    else:
        print(f"{nesne.plaka} bu plakaya sahip arac yok")

arac_id=int(input("bir arac id si giriniz "))
plaka=input("bir plaka giriniz ")
if arac_servisi.plaka_guncelle(arac_id,plaka)==True:
    print(f"{plaka} plakası başarıyla güncellendi")
else:
    print(f"{plaka} plakasının güncellemesi başarısız oldu")

arac_id=int(input("bir arac id si giriniz "))
durum=input("bir arac durumu giriniz ")
if arac_servisi.arac_durumu_guncelle(arac_id,durum)==True:
    print(f"{durum} durumu başarıyla güncellendi")
else:
    print(f"{durum} durumunun güncellemesi başarısız oldu")

arac_id=int(input("bir arac id si giriniz "))
if arac_servisi.arac_sil(arac_id)==True:
    print(f"{arac_id} id li arac başarıyla silindi")
else:
    print(f"{arac_id} id li arac için silme işlemi başarısız oldu")

print(f"toplam arac sayısı: {AracTemel.arac_sayisini_getir()}")

sirali_araclar = sorted(arac_repository.tum_araclari_getir())
for nesne in sirali_araclar:
    print(f" aracın menzili: {nesne.menzil_hesapla()} , arac bilgileri: {nesne.arac_bilgisi()} ")
