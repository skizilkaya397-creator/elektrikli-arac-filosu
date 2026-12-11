from datetime import datetime
from .implementations import YavasSarjOturumu, HizliSarjOturumu, GunesEnerjiliSarjOturumu, SarjOturumuServisi
from .repository import SarjOturumuRepository

repository = SarjOturumuRepository()
servis = SarjOturumuServisi(repository)

nesne1 = YavasSarjOturumu("OT001", "ARAC001", "Hitit İstasyonu", datetime(2026, 12, 6, 14, 0), 20, 80, 60, 11, 3.5, True)
nesne2 = HizliSarjOturumu("OT002", "ARAC002", "Merkez İstasyon", datetime(2026, 12, 6, 15, 0), 30, 80, 80, 100, 3.5, 20)
nesne3 = GunesEnerjiliSarjOturumu("OT003", "ARAC003", "Güneş İstasyonu", datetime(2026, 12, 6, 16, 0), 10, 90, 70, 22, 3.5, 60)

oturumlar = [nesne1, nesne2, nesne3]

print("ŞARJ OTURUMU PLANLAMA VE YÖNETİM SİSTEMİ")

for oturum in oturumlar:
    servis.oturum_planla(oturum)
    print("\nOturum başarıyla planlandı!")
    print("Oturum ID:", oturum.oturum_id)
    print("Araç ID:", oturum.arac_id)
    print("İstasyon:", oturum.istasyon_adi)
    print("Başlangıç seviyesi:", oturum.baslangic_seviyesi)
    print("Hedef seviyesi:", oturum.hedef_seviyesi)
    print("Durum:", oturum.durum)

    servis.oturum_baslat(oturum.oturum_id)
    print("\nOturum başlatıldı!")
    print("Yeni durum:", oturum.durum)

    sure = servis.sure_hesapla(oturum.oturum_id)
    maliyet = servis.maliyet_hesapla(oturum.oturum_id)

    print("\nŞarj Bilgileri")
    print("Tahmini süre:", round(sure, 2), "dakika")
    print("Şarj maliyeti:", round(maliyet, 2), "TL")
    print("İhtiyaç duyulan enerji:", oturum.enerji_ihtiyaci_hesapla(), "kWh")

    if oturum.oturum_id == "OT002":
        servis.oturum_iptal_et(oturum.oturum_id)
        print("\nOturum iptal edildi!")
    else:
        servis.oturum_tamamla(oturum.oturum_id)
        print("\nOturum tamamlandı!")

    print("Son durum:", oturum.durum)

print("\nARAC001 ŞARJ GEÇMİŞİ")
gecmis = servis.arac_gecmisini_getir("ARAC001")

for oturum in gecmis:
    print("Oturum ID:", oturum.oturum_id)
    print("İstasyon:", oturum.istasyon_adi)
    print("Durum:", oturum.durum)

print("\nTAMAMLANAN OTURUMLAR")
tamamlananlar = repository.duruma_gore_listele("tamamlandi")

for oturum in tamamlananlar:
    print("Oturum ID:", oturum.oturum_id)

print("\nİPTAL EDİLEN OTURUMLAR")
iptal_edilenler = repository.duruma_gore_listele("iptal_edildi")

for oturum in iptal_edilenler:
    print("Oturum ID:", oturum.oturum_id)

print("\nGENEL ŞARJ İSTATİSTİKLERİ")
print("Toplam oturum sayısı:", repository.oturum_sayisi())
print("Toplam enerji tüketimi:", round(repository.toplam_enerji_hesapla(), 2), "kWh")
print("Toplam şarj maliyeti:", round(repository.toplam_maliyet_hesapla(), 2), "TL")
print("Toplam şarj süresi:", round(repository.toplam_sarj_suresi(), 2), "dakika")
print("Ortalama şarj süresi:", round(repository.ortalama_sarj_suresi(), 2), "dakika")

print("\nDURUM İSTATİSTİKLERİ")
durumlar = repository.durum_istatistikleri()

for durum, sayi in durumlar.items():
    print(durum, ":", sayi)

print("\nARAÇ İSTATİSTİKLERİ")
araclar = repository.arac_istatistikleri()

for arac_id, sayi in araclar.items():
    print(arac_id, ":", sayi, "oturum")

print("\nİSTASYON İSTATİSTİKLERİ")
istasyonlar = repository.istasyon_istatistikleri()

for istasyon, sayi in istasyonlar.items():
    print(istasyon, ":", sayi, "oturum")

print("\nMALİYET ANALİZİ")
en_yuksek = repository.en_yuksek_maliyetli_oturum()
en_dusuk = repository.en_dusuk_maliyetli_oturum()

if en_yuksek is not None:
    print("En yüksek maliyetli oturum:", en_yuksek.oturum_id)
    print("Maliyeti:", round(en_yuksek.maliyet_hesapla(), 2), "TL")

if en_dusuk is not None:
    print("En düşük maliyetli oturum:", en_dusuk.oturum_id)
    print("Maliyeti:", round(en_dusuk.maliyet_hesapla(), 2), "TL")

print("\nEN ÇOK KULLANILAN KAYNAKLAR")
print("En fazla oturum yapan araç:", repository.en_cok_oturum_yapilan_arac())
print("En çok kullanılan istasyon:", repository.en_cok_kullanilan_istasyon())

print("\nTAMAMLANAN OTURUMLARIN ANALİZİ")
print("Tamamlanan oturum maliyeti:", round(repository.tamamlanan_oturum_maliyeti(), 2), "TL")
print("Tamamlanan oturum enerjisi:", round(repository.tamamlanan_oturum_enerjisi(), 2), "kWh")

print("\nARAÇ BAZLI ANALİZ")
arac_durumlari = repository.araca_gore_durum_istatistikleri("ARAC001")

for durum, sayi in arac_durumlari.items():
    print(durum, ":", sayi)
