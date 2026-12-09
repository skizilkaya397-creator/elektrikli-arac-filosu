from app.modules.module_3.base import (
    GECERLI_DURUMLAR,
    IZINLI_GECISLER,
    SeferHatasi,
    SeferTemeli,
)
from app.modules.module_3.implementations import (
    HizmetSeferi,
    TeslimatSeferi,
    YolcuSeferi,
)
from app.modules.module_3.repository import SeferDeposu


basarili_sayisi = 0
hatali_sayisi = 0


def kontrol_et(kosul, basarili_mesaj, hatali_mesaj):
    global basarili_sayisi
    global hatali_sayisi
    if kosul:
        basarili_sayisi = basarili_sayisi + 1
        print("[BASARILI]", basarili_mesaj)
    else:
        hatali_sayisi = hatali_sayisi + 1
        print("[HATALI]", hatali_mesaj)


def temel_sinif_testleri():
    print("\n--- SeferTemeli Testleri ---")

    soyut_hata_cikti = False
    try:
        SeferTemeli("SFR-01", "ARC-01", "Ali Veli", 15.0, "2026-12-08")
    except TypeError:
        soyut_hata_cikti = True
    kontrol_et(
        soyut_hata_cikti,
        "SeferTemeli dogrudan orneklendirilemedi.",
        "SeferTemeli dogrudan orneklendirilmemeliydi.",
    )

    durumlar_tamam = (
        "planlandi" in GECERLI_DURUMLAR
        and "aktif" in GECERLI_DURUMLAR
        and "tamamlandi" in GECERLI_DURUMLAR
        and "iptal_edildi" in GECERLI_DURUMLAR
    )
    kontrol_et(
        durumlar_tamam,
        "Gecerli durum sabitleri eksiksiz.",
        "Gecerli durum sabitlerinde eksiklik var.",
    )

    gecis_tamam = (
        "aktif" in IZINLI_GECISLER["planlandi"]
        and len(IZINLI_GECISLER["tamamlandi"]) == 0
    )
    kontrol_et(
        gecis_tamam,
        "Durum gecis kurallari dogru tanimli.",
        "Durum gecis kurallari hatali.",
    )

    mesafe_hatasi_cikti = False
    try:
        TeslimatSeferi("SFR-02", "ARC-01", "Ali Veli", -5, "2026-12-08", 20.0, 1)
    except SeferHatasi:
        mesafe_hatasi_cikti = True
    kontrol_et(
        mesafe_hatasi_cikti,
        "Negatif mesafe icin SeferHatasi firlatildi.",
        "Negatif mesafe icin SeferHatasi firlatilmadi.",
    )
def teslimat_seferi_testleri():
    print("\n--- TeslimatSeferi Testleri ---")

    sefer = TeslimatSeferi(
        "TSL-01",
        "ARC-10",
        "Ahmet Yilmaz",
        20.0,
        "2026-12-08",
        40.0,
        2,
    )
    kontrol_et(
        sefer.sefer_id == "TSL-01" and sefer.paket_agirligi_kg == 40.0,
        "TeslimatSeferi alanlari dogru atandi.",
        "TeslimatSeferi alanlari beklenen degerde degil.",
    )

    batarya = sefer.batarya_tuketimi_hesapla()
    sure = sefer.tahmini_sure_dakika()
    kontrol_et(
        batarya == 5.7 and sure == 42.7,
        "TeslimatSeferi batarya (5.7) ve sure (42.7) hesaplari dogru.",
        "TeslimatSeferi hesaplamalari hatali: " + str(batarya) + ", " + str(sure),
    )

    yeni_durak = sefer.durak_ekle(3)
    kontrol_et(
        yeni_durak == 5 and sefer.durak_sayisi == 5,
        "durak_ekle metodu durak sayisini 5 yapti.",
        "durak_ekle metodu beklenen sonucu vermedi.",
    )

    sefer.durum = "aktif"
    sefer.durum = "tamamlandi"
    gecersiz_gecis_hatasi = False
    try:
        sefer.durum = "aktif"
    except SeferHatasi:
        gecersiz_gecis_hatasi = True
    kontrol_et(
        gecersiz_gecis_hatasi,
        "tamamlandi durumundan aktif duruma gecis engellendi.",
        "tamamlandi durumundan aktif duruma gecis engellenemedi.",
    )

def yolcu_seferi_testleri():
    print("\n--- YolcuSeferi Testleri ---")

    acik_sefer = YolcuSeferi(
        "YLC-01",
        "ARC-20",
        "Zeynep Kaya",
        25.0,
        "2026-12-08",
        10,
        True,
    )
    kapali_sefer = YolcuSeferi(
        "YLC-02",
        "ARC-20",
        "Zeynep Kaya",
        25.0,
        "2026-12-08",
        10,
        False,
    )

    acik_batarya = acik_sefer.batarya_tuketimi_hesapla()
    kapali_batarya = kapali_sefer.batarya_tuketimi_hesapla()
    sure = acik_sefer.tahmini_sure_dakika()

    kontrol_et(
        acik_batarya == 6.8 and kapali_batarya == 5.8 and sure == 45.0,
        "YolcuSeferi batarya ve sure hesaplari dogru.",
        "YolcuSeferi hesaplari beklenen degerde degil.",
    )

    guncel_yolcu = acik_sefer.yolcu_ekle(4)
    kontrol_et(
        guncel_yolcu == 14 and acik_sefer.yolcu_sayisi == 14,
        "yolcu_ekle metodu yolcu sayisini 14 yapti.",
        "yolcu_ekle metodu beklenen sonucu vermedi.",
    )

    klima_hatasi = False
    try:
        YolcuSeferi("YLC-03", "ARC-20", "Zeynep", 20.0, "2026-12-08", 5, "acik")
    except SeferHatasi:
        klima_hatasi = True
    kontrol_et(
        klima_hatasi,
        "Bool olmayan klima degeri icin SeferHatasi firlatildi.",
        "Bool olmayan klima degeri icin SeferHatasi firlatilmadi.",
    )

def hizmet_seferi_testleri():
    print("\n--- HizmetSeferi Testleri ---")

    sefer = HizmetSeferi(
        "HZM-01",
        "ARC-30",
        "Murat Demir",
        20.0,
        "2026-12-08",
        "bakim",
        30,
    )
    batarya = sefer.batarya_tuketimi_hesapla()
    sure = sefer.tahmini_sure_dakika()

    kontrol_et(
        batarya == 4.4 and sure == 60.0,
        "HizmetSeferi batarya (4.4) ve sure (60.0) hesaplari dogru.",
        "HizmetSeferi hesaplari beklenen degerde degil.",
    )

    yeni_sure = sefer.saha_suresi_artir(15)
    kontrol_et(
        yeni_sure == 45 and sefer.saha_suresi_dakika == 45,
        "saha_suresi_artir metodu saha suresini 45 yapti.",
        "saha_suresi_artir metodu beklenen sonucu vermedi.",
    )

    tur_hatasi = False
    try:
        HizmetSeferi("HZM-02", "ARC-30", "Murat", 12.0, "2026-12-08", "   ", 20)
    except SeferHatasi:
        tur_hatasi = True
    kontrol_et(
        tur_hatasi,
        "Bos hizmet_turu icin SeferHatasi firlatildi.",
        "Bos hizmet_turu icin SeferHatasi firlatilmadi.",
    )

def sefer_deposu_testleri():
    print("\n--- SeferDeposu Testleri ---")

    depo = SeferDeposu()
    s1 = TeslimatSeferi("D-01", "ARC-01", "Ahmet Yilmaz", 20.0, "2026-12-08", 30.0, 2)
    s2 = YolcuSeferi("D-02", "ARC-02", "Zeynep Kaya", 25.0, "2026-12-08", 12, False)
    s3 = HizmetSeferi("D-03", "ARC-01", "Ahmet Yilmaz", 15.0, "2026-12-09", "bakim", 30)

    depo.ekle(s1)
    depo.ekle(s2)
    depo.ekle(s3)

    kontrol_et(
        depo.sefer_sayisi() == 3,
        "Depoya 3 sefer basariyla eklendi.",
        "Depodaki sefer sayisi 3 olmaliydi.",
    )

    mukerrer_hatasi = False
    try:
        depo.ekle(s1)
    except SeferHatasi:
        mukerrer_hatasi = True
    kontrol_et(
        mukerrer_hatasi,
        "Mukerrer sefer_id icin SeferHatasi firlatildi.",
        "Mukerrer sefer_id icin SeferHatasi firlatilmadi.",
    )

    bulunan = depo.id_ile_bul("D-02")
    arac_seferleri = depo.araca_gore_getir("ARC-01")
    surucu_seferleri = depo.surucuye_gore_getir("ahmet yilmaz")
    tarih_seferleri = depo.tarihe_gore_getir("2026-12-08")

    kontrol_et(
        bulunan is s2
        and len(arac_seferleri) == 2
        and len(surucu_seferleri) == 2
        and len(tarih_seferleri) == 2,
        "ID bulma ve arac/surucu/tarih filtreleme metotlari dogru calisiyor.",
        "Arama veya filtreleme metotlarinda uyusmazlik var.",
    )

    s1.durum = "aktif"
    aktif_seferler = depo.duruma_gore_getir("aktif")
    ozet = depo.durum_ozeti()
    kontrol_et(
        len(aktif_seferler) == 1 and ozet["aktif"] == 1 and ozet["planlandi"] == 2,
        "Duruma gore filtreleme ve durum_ozeti dogru calisiyor.",
        "Durum filtreleme veya ozet hatali.",
    )

    silindi = depo.id_ile_sil("D-02")
    depo.temizle()
    kontrol_et(
        silindi and depo.sefer_sayisi() == 0,
        "id_ile_sil ve temizle metotlari dogru calisiyor.",
        "Silme veya temizleme isleminde hata var.",
    )


def tum_testleri_calistir():
    temel_sinif_testleri()
    teslimat_seferi_testleri()
    yolcu_seferi_testleri()
    hizmet_seferi_testleri()
    sefer_deposu_testleri()

    print("\n=== TEST OZETI ===")
    print("Basarili kontrol sayisi:", basarili_sayisi)
    print("Hatali kontrol sayisi:", hatali_sayisi)


if __name__ == "__main__":
    tum_testleri_calistir()