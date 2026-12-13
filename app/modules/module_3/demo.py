from .base import SeferHatasi
from .implementations import HizmetSeferi, TeslimatSeferi, YolcuSeferi
from .repository import SeferDeposu


def sefer_bilgisi_yazdir(sefer):
    batarya = sefer.batarya_tuketimi_hesapla()
    sure = sefer.tahmini_sure_dakika()
    print(sefer.ozet_bilgi())
    print("  Tahmini Batarya Tuketimi (kWh):", batarya)
    print("  Tahmini Sure (dakika):", sure)


def hatali_senaryolari_calistir(depo, teslimat):
    print("\n--- Hata Senaryolari ---")

    try:
        TeslimatSeferi("SFR-HATA", "ARC-01", "Ahmet Yilmaz", -10, "2026-12-07", 25, 1)
    except SeferHatasi as hata:
        print("Beklenen mesafe hatasi yakalandi:", hata)

    try:
        depo.ekle(teslimat)
    except SeferHatasi as hata:
        print("Beklenen mukerrer kayit hatasi yakalandi:", hata)

    try:
        teslimat.durum = "tamamlandi"
    except SeferHatasi as hata:
        print("Beklenen gecersiz gecis hatasi yakalandi:", hata)


def demo_calistir():
    depo = SeferDeposu()

    teslimat = TeslimatSeferi(
        "SFR-101",
        "ARC-01",
        "Ahmet Yilmaz",
        24.0,
        "2026-12-07",
        45.0,
        3,
    )
    yolcu = YolcuSeferi(
        "SFR-102",
        "ARC-02",
        "Zeynep Kaya",
        35.0,
        "2026-12-07",
        14,
        True,
    )
    hizmet = HizmetSeferi(
        "SFR-103",
        "ARC-03",
        "Murat Demir",
        18.0,
        "2026-12-07",
        "saha_kontrol",
        40,
    )

    depo.ekle(teslimat)
    depo.ekle(yolcu)
    depo.ekle(hizmet)

    print("--- Kayitli Seferler ---")
    for sefer in depo.tumunu_getir():
        sefer_bilgisi_yazdir(sefer)

    print("\n--- Guncelleme ve Durum Gecisleri ---")
    teslimat.durak_ekle(2)
    teslimat.durum = "aktif"
    print("Teslimat yeni durak sayisi:", teslimat.durak_sayisi, "| Durum:", teslimat.durum)

    yolcu.yolcu_ekle(3)
    yolcu.durum = "aktif"
    yolcu.durum = "tamamlandi"
    print("Yolcu yeni sayisi:", yolcu.yolcu_sayisi, "| Durum:", yolcu.durum)

    hizmet.saha_suresi_artir(15)
    hizmet.durum = "iptal_edildi"
    print("Hizmet yeni saha suresi:", hizmet.saha_suresi_dakika, "| Durum:", hizmet.durum)

    print("\n--- Filtreleme ve Durum Ozeti ---")
    aktif_seferler = depo.duruma_gore_getir("aktif")
    print("Aktif sefer sayisi:", len(aktif_seferler))
    print("Durum ozeti:", depo.durum_ozeti())

    print("\n--- Sinif ve Statik Metotlar ---")
    veri = {"sefer_id": "SFR-104", "arac_id": "ARC-01", "surucu_adi": "Ali Can", "mesafe_km": 12.0,
            "sefer_tarihi": "2026-12-08", "yolcu_sayisi": 4}
    yeni_sefer = YolcuSeferi.sozlukten_olustur(veri)
    yeni_depo = SeferDeposu.seferlerle_olustur([teslimat, yeni_sefer])
    print("Yeni depodaki sefer sayisi:", yeni_depo.sefer_sayisi())
    print("'aktif' gecerli bir durum mu:", YolcuSeferi.durum_gecerli_mi("aktif"))
    print("Teslimat suresi (saat):", YolcuSeferi.dakikayi_saate_cevir(teslimat.tahmini_sure_dakika()))

    hatali_senaryolari_calistir(depo, teslimat)


if __name__ == "__main__":
    demo_calistir()
