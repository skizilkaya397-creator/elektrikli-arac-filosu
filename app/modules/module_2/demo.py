from datetime import datetime
from .implementations import YavasSarjOturumu, HizliSarjOturumu, GunesEnerjiliSarjOturumu, SarjOturumuServisi
from .repository import SarjOturumuRepository


# Sarj modulu icin bagimsiz demo senaryosunu calistirir.
def demo_calistir():
    repository = SarjOturumuRepository()
    servis = SarjOturumuServisi(repository)

    nesne1 = YavasSarjOturumu("OT001", "ARC-01", "Hitit İstasyonu", datetime(2026, 12, 6, 14, 0), 20, 80, 60, 11, 3.5, True)
    nesne2 = HizliSarjOturumu("OT002", "ARC-02", "Merkez İstasyon", datetime(2026, 12, 6, 15, 0), 30, 80, 80, 100, 3.5, 20)
    nesne3 = GunesEnerjiliSarjOturumu("OT003", "ARC-03", "Güneş İstasyonu", datetime(2026, 12, 6, 16, 0), 10, 90, 70, 22, 3.5, 60)

    oturumlar = [nesne1, nesne2, nesne3]

    print("ŞARJ OTURUMU PLANLAMA VE YÖNETİM SİSTEMİ")

    for oturum in oturumlar:
        servis.oturum_planla(oturum)
        print("\nOturum başarıyla planlandı!")
        print("Oturum ID:", oturum.oturum_id)
        print("Araç ID:", oturum.arac_id)
        print("İstasyon:", oturum.istasyon_adi)
        print("Başlangıç seviyesi:", oturum.baslangic_seviyesi)
        print("Hedef seviyesi:", oturum.hedef_seviye)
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

    print("\nARC-01 ŞARJ GEÇMİŞİ")
    gecmis = servis.arac_gecmisini_getir("ARC-01")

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


if __name__ == "__main__":
    demo_calistir()
