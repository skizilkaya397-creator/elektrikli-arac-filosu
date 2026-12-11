from .implementations import (
    ElektrikliAraba,
    ElektrikliVan,
    ElektrikliMinibus,
    AracServisi
)
from .repository import AracRepository
from .base import AracTemel


def demo_calistir():
    araclar = [
        ElektrikliAraba("ARC-01", "19ABC123", "Tesla Model 3", 75, 90, "kullanilabilir", 0.15, 5),
        ElektrikliVan("ARC-02", "19DEF456", "Ford E-Transit", 68, 65, "seferde", 0.22, 1200),
        ElektrikliMinibus("ARC-03", "19GHI789", "Mercedes eSprinter", 90, 80, "kullanilabilir", 0.20, 16)
    ]

    servis = AracServisi(araclar)
    repository = AracRepository()

    print("--- Tum Araclar ---")
    for arac in servis.tum_araclari_listele():
        print(arac.arac_bilgisi())

    print("--- Duruma Gore Araclar ---")
    for durum in AracTemel.durumlar_listesi():
        bulunanlar = servis.duruma_gore_araclari_listele(durum)
        for arac in bulunanlar:
            print(durum, arac.plaka, arac.model)

    print("--- Arac Turleri ---")
    for tur in ("Elektrikli Araba", "Elektrikli Van", "Elektrikli Minibüs"):
        bulunanlar = servis.ture_gore_araclari_listele(tur)
        for arac in bulunanlar:
            print(tur, arac.arac_bilgisi())

    print("--- Dusuk Bataryali Araclar ---")
    for arac in servis.dusuk_bataryali_araclari_listele(70):
        print(arac.plaka, arac.batarya_seviyesi)

    print("--- Plakaya Gore Arama ---")
    for arac in araclar:
        bulunan = servis.plakaya_gore_arac_bul(arac.plaka)
        if bulunan is not None:
            print(bulunan.arac_bilgisi())

    print("--- Menzil Siralamasi ---")
    for arac in servis.menzil_siralama():
        print(arac.plaka, arac.menzil_hesapla())

    print("--- Batarya Raporu ---")
    for bilgi in servis.batarya_durum_raporu():
        print(bilgi)

    print("--- Genel Bilgiler ---")
    print("Arac sayisi:", servis.arac_sayisini_getir())
    print("Toplam kapasite:", servis.toplam_batarya_kapasitesi())
    print("Mevcut enerji:", servis.toplam_mevcut_enerji())
    print("Ortalama batarya:", servis.ortalama_batarya_seviyesi())
    print("Durum ozeti:", servis.durum_ozeti())
    print("Tur ozeti:", servis.tur_ozeti())

    print("--- Repository Kontrolu ---")
    print("Depo bos mu:", repository.depo_bos_mu(araclar))
    print("Repository arac sayisi:", repository.arac_sayisini_getir(araclar))


if __name__ == "__main__":
    demo_calistir()


