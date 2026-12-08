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