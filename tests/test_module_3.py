from app.modules.module_3.base import (
    GECERLI_DURUMLAR,
    IZINLI_GECISLER,
    SeferHatasi,
    SeferTemeli,
)
from app.modules.module_3.implementations import (
    HizmetSeferi,
    SeferServisi,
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


def test_sefer_temeli_yapisi():
    print("\n--- SeferTemeli Yapi Testleri ---")

    soyut_hata_cikti = False
    try:
        SeferTemeli("T-01", "A-01", "Ali Veli", 10.0, "2026-12-10")
    except TypeError:
        soyut_hata_cikti = True
    kontrol_et(
        soyut_hata_cikti,
        "SeferTemeli dogrudan orneklendirilemedi.",
        "SeferTemeli dogrudan orneklendirilmemeliydi.",
    )

    durum_listesi_dogru = (
        len(GECERLI_DURUMLAR) == 4
        and "planlandi" in GECERLI_DURUMLAR
        and "aktif" in GECERLI_DURUMLAR
        and "tamamlandi" in GECERLI_DURUMLAR
        and "iptal_edildi" in GECERLI_DURUMLAR
    )
    kontrol_et(
        durum_listesi_dogru,
        "GECERLI_DURUMLAR sabitleri tam ve dogru.",
        "GECERLI_DURUMLAR sabitlerinde eksiklik var.",
    )

    gecis_haritasi_dogru = (
        "aktif" in IZINLI_GECISLER["planlandi"]
        and "iptal_edildi" in IZINLI_GECISLER["planlandi"]
        and "tamamlandi" in IZINLI_GECISLER["aktif"]
        and "iptal_edildi" in IZINLI_GECISLER["aktif"]
        and len(IZINLI_GECISLER["tamamlandi"]) == 0
        and len(IZINLI_GECISLER["iptal_edildi"]) == 0
    )
    kontrol_et(
        gecis_haritasi_dogru,
        "IZINLI_GECISLER kurallari beklenen sekilde tanimli.",
        "IZINLI_GECISLER kurallarinda uyumsuzluk var.",
    )


def test_sefer_temeli_hatali_alanlar():
    print("\n--- SeferTemeli Hatali Alan Testleri ---")

    bos_id_hata = False
    try:
        TeslimatSeferi("", "A-01", "Ali Veli", 10.0, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        bos_id_hata = True
    kontrol_et(
        bos_id_hata,
        "Bos sefer_id icin SeferHatasi firlatildi.",
        "Bos sefer_id icin SeferHatasi firlatilmadi.",
    )

    bos_arac_hata = False
    try:
        TeslimatSeferi("T-02", "", "Ali Veli", 10.0, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        bos_arac_hata = True
    kontrol_et(
        bos_arac_hata,
        "Bos arac_id icin SeferHatasi firlatildi.",
        "Bos arac_id icin SeferHatasi firlatilmadi.",
    )

    bos_surucu_hata = False
    try:
        TeslimatSeferi("T-03", "A-01", "  ", 10.0, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        bos_surucu_hata = True
    kontrol_et(
        bos_surucu_hata,
        "Bos surucu_adi icin SeferHatasi firlatildi.",
        "Bos surucu_adi icin SeferHatasi firlatilmadi.",
    )

    sifir_mesafe_hata = False
    try:
        TeslimatSeferi("T-04", "A-01", "Ali Veli", 0, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        sifir_mesafe_hata = True
    kontrol_et(
        sifir_mesafe_hata,
        "Sifir mesafe icin SeferHatasi firlatildi.",
        "Sifir mesafe icin SeferHatasi firlatilmadi.",
    )

    negatif_mesafe_hata = False
    try:
        TeslimatSeferi("T-05", "A-01", "Ali Veli", -8.5, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        negatif_mesafe_hata = True
    kontrol_et(
        negatif_mesafe_hata,
        "Negatif mesafe icin SeferHatasi firlatildi.",
        "Negatif mesafe icin SeferHatasi firlatilmadi.",
    )

    bool_mesafe_hata = False
    try:
        TeslimatSeferi("T-06", "A-01", "Ali Veli", True, "2026-12-10", 15.0, 1)
    except SeferHatasi:
        bool_mesafe_hata = True
    kontrol_et(
        bool_mesafe_hata,
        "Boolean mesafe icin SeferHatasi firlatildi.",
        "Boolean mesafe icin SeferHatasi firlatilmadi.",
    )

    bos_tarih_hata = False
    try:
        TeslimatSeferi("T-07", "A-01", "Ali Veli", 10.0, "", 15.0, 1)
    except SeferHatasi:
        bos_tarih_hata = True
    kontrol_et(
        bos_tarih_hata,
        "Bos sefer_tarihi icin SeferHatasi firlatildi.",
        "Bos sefer_tarihi icin SeferHatasi firlatilmadi.",
    )


def test_teslimat_seferi_islemleri():
    print("\n--- TeslimatSeferi Islem Testleri ---")

    sefer = TeslimatSeferi(
        "TSL-101",
        "ARC-01",
        "Ahmet Yilmaz",
        20.0,
        "2026-12-10",
        40.0,
        2,
    )

    alanlar_dogru = (
        sefer.sefer_id == "TSL-101"
        and sefer.arac_id == "ARC-01"
        and sefer.surucu_adi == "Ahmet Yilmaz"
        and sefer.mesafe_km == 20.0
        and sefer.sefer_tarihi == "2026-12-10"
        and sefer.paket_agirligi_kg == 40.0
        and sefer.durak_sayisi == 2
        and sefer.durum == "planlandi"
    )
    kontrol_et(
        alanlar_dogru,
        "TeslimatSeferi baslangic ozellikleri dogru.",
        "TeslimatSeferi baslangic ozellikleri hatali.",
    )

    batarya = sefer.batarya_tuketimi_hesapla()
    sure = sefer.tahmini_sure_dakika()
    kontrol_et(
        batarya == 5.7 and sure == 42.7,
        "TeslimatSeferi batarya (5.7) ve sure (42.7) dogru hesaplandi.",
        "TeslimatSeferi hesaplamalari hatali: " + str(batarya) + " / " + str(sure),
    )

    yeni_durak = sefer.durak_ekle(2)
    kontrol_et(
        yeni_durak == 4 and sefer.durak_sayisi == 4,
        "durak_ekle durak sayisini 4 olarak guncelledi.",
        "durak_ekle durak sayisini beklenen degere getirmedi.",
    )

    ozet = sefer.ozet_bilgi()
    kontrol_et(
        "TSL-101" in ozet and "planlandi" in ozet,
        "ozet_bilgi sefer_id ve durum bilgisini iceriyor.",
        "ozet_bilgi beklenen metni uretmedi.",
    )

    sifir_agirlik_hata = False
    try:
        TeslimatSeferi("TSL-102", "ARC-01", "Ali", 15.0, "2026-12-10", 0, 1)
    except SeferHatasi:
        sifir_agirlik_hata = True
    kontrol_et(
        sifir_agirlik_hata,
        "Sifir paket agirligi icin SeferHatasi firlatildi.",
        "Sifir paket agirligi icin SeferHatasi firlatilmadi.",
    )

    sifir_durak_hata = False
    try:
        TeslimatSeferi("TSL-103", "ARC-01", "Ali", 15.0, "2026-12-10", 10.0, 0)
    except SeferHatasi:
        sifir_durak_hata = True
    kontrol_et(
        sifir_durak_hata,
        "Sifir durak sayisi icin SeferHatasi firlatildi.",
        "Sifir durak sayisi icin SeferHatasi firlatilmadi.",
    )

    negatif_durak_hata = False
    try:
        sefer.durak_ekle(-1)
    except SeferHatasi:
        negatif_durak_hata = True
    kontrol_et(
        negatif_durak_hata,
        "Negatif durak ekleme icin SeferHatasi firlatildi.",
        "Negatif durak ekleme icin SeferHatasi firlatilmadi.",
    )


def test_yolcu_seferi_islemleri():
    print("\n--- YolcuSeferi Islem Testleri ---")

    acik = YolcuSeferi(
        "YLC-201",
        "ARC-02",
        "Zeynep Kaya",
        25.0,
        "2026-12-10",
        10,
        True,
    )
    kapali = YolcuSeferi(
        "YLC-202",
        "ARC-02",
        "Zeynep Kaya",
        25.0,
        "2026-12-10",
        10,
        False,
    )

    acik_batarya = acik.batarya_tuketimi_hesapla()
    kapali_batarya = kapali.batarya_tuketimi_hesapla()
    sure = acik.tahmini_sure_dakika()

    kontrol_et(
        acik_batarya == 6.8 and kapali_batarya == 5.8 and sure == 45.0,
        "YolcuSeferi klima acik/kapali batarya ve sure hesaplari dogru.",
        "YolcuSeferi hesaplamalari hatali.",
    )

    yeni_yolcu = acik.yolcu_ekle(5)
    kontrol_et(
        yeni_yolcu == 15 and acik.yolcu_sayisi == 15,
        "yolcu_ekle yolcu sayisini 15 olarak guncelledi.",
        "yolcu_ekle beklenen sonucu vermedi.",
    )

    sifir_yolcu_hata = False
    try:
        YolcuSeferi("YLC-203", "ARC-02", "Zeynep", 20.0, "2026-12-10", 0, False)
    except SeferHatasi:
        sifir_yolcu_hata = True
    kontrol_et(
        sifir_yolcu_hata,
        "Sifir yolcu sayisi icin SeferHatasi firlatildi.",
        "Sifir yolcu sayisi icin SeferHatasi firlatilmadi.",
    )

    metin_klima_hata = False
    try:
        YolcuSeferi("YLC-204", "ARC-02", "Zeynep", 20.0, "2026-12-10", 5, "True")
    except SeferHatasi:
        metin_klima_hata = True
    kontrol_et(
        metin_klima_hata,
        "Metin klima degeri icin SeferHatasi firlatildi.",
        "Metin klima degeri icin SeferHatasi firlatilmadi.",
    )

    sifir_ekleme_hata = False
    try:
        acik.yolcu_ekle(0)
    except SeferHatasi:
        sifir_ekleme_hata = True
    kontrol_et(
        sifir_ekleme_hata,
        "Sifir yolcu ekleme icin SeferHatasi firlatildi.",
        "Sifir yolcu ekleme icin SeferHatasi firlatilmadi.",
    )


def test_hizmet_seferi_islemleri():
    print("\n--- HizmetSeferi Islem Testleri ---")

    sefer = HizmetSeferi(
        "HZM-301",
        "ARC-03",
        "Murat Demir",
        20.0,
        "2026-12-10",
        "bakim",
        30,
    )

    batarya = sefer.batarya_tuketimi_hesapla()
    sure = sefer.tahmini_sure_dakika()
    kontrol_et(
        batarya == 4.4 and sure == 60.0,
        "HizmetSeferi batarya (4.4) ve sure (60.0) dogru hesaplandi.",
        "HizmetSeferi hesaplamalari hatali.",
    )

    yeni_sure = sefer.saha_suresi_artir(15)
    kontrol_et(
        yeni_sure == 45 and sefer.saha_suresi_dakika == 45,
        "saha_suresi_artir saha suresini 45 dakikaya cikardi.",
        "saha_suresi_artir beklenen sonucu vermedi.",
    )

    bos_tur_hata = False
    try:
        HizmetSeferi("HZM-302", "ARC-03", "Murat", 12.0, "2026-12-10", "", 20)
    except SeferHatasi:
        bos_tur_hata = True
    kontrol_et(
        bos_tur_hata,
        "Bos hizmet_turu icin SeferHatasi firlatildi.",
        "Bos hizmet_turu icin SeferHatasi firlatilmadi.",
    )

    negatif_saha_hata = False
    try:
        HizmetSeferi("HZM-303", "ARC-03", "Murat", 12.0, "2026-12-10", "bakim", -10)
    except SeferHatasi:
        negatif_saha_hata = True
    kontrol_et(
        negatif_saha_hata,
        "Negatif saha suresi icin SeferHatasi firlatildi.",
        "Negatif saha suresi icin SeferHatasi firlatilmadi.",
    )

    negatif_artir_hata = False
    try:
        sefer.saha_suresi_artir(-5)
    except SeferHatasi:
        negatif_artir_hata = True
    kontrol_et(
        negatif_artir_hata,
        "Negatif saha suresi artirma icin SeferHatasi firlatildi.",
        "Negatif saha suresi artirma icin SeferHatasi firlatilmadi.",
    )


def test_sefer_deposu_islemleri():
    print("\n--- SeferDeposu Islem Testleri ---")

    depo = SeferDeposu()
    s1 = TeslimatSeferi("S-03", "ARC-01", "Ahmet Yilmaz", 20.0, "2026-12-10", 30.0, 2)
    s2 = YolcuSeferi("S-01", "ARC-02", "Zeynep Kaya", 35.0, "2026-12-10", 12, True)
    s3 = HizmetSeferi("S-02", "ARC-01", "Ahmet Yilmaz", 15.0, "2026-12-11", "bakim", 30)

    depo.ekle(s1)
    depo.ekle(s2)
    depo.ekle(s3)

    kontrol_et(
        depo.sefer_sayisi() == 3 and len(depo.tumunu_getir()) == 3,
        "Depoya 3 sefer eklendi ve sayim dogru.",
        "Depodaki sefer sayisi veya liste uzunlugu hatali.",
    )

    mukerrer_hata = False
    try:
        depo.ekle(s1)
    except SeferHatasi:
        mukerrer_hata = True
    kontrol_et(
        mukerrer_hata,
        "Mukerrer sefer_id eklendiginde SeferHatasi firlatildi.",
        "Mukerrer sefer_id eklendiginde SeferHatasi firlatilmadi.",
    )

    tip_hata = False
    try:
        depo.ekle("gecersiz_nesne")
    except SeferHatasi:
        tip_hata = True
    kontrol_et(
        tip_hata,
        "SeferTemeli olmayan nesne icin SeferHatasi firlatildi.",
        "SeferTemeli olmayan nesne icin SeferHatasi firlatilmadi.",
    )

    bulunan = depo.id_ile_bul("S-02")
    yok_olan = depo.id_ile_bul("S-999")
    kontrol_et(
        bulunan is s3 and yok_olan is None,
        "id_ile_bul dogru kaydi dondurdu ve olmayan ID icin None verdi.",
        "id_ile_bul beklenen sonucu vermedi.",
    )

    arac_seferleri = depo.araca_gore_getir("ARC-01")
    surucu_seferleri = depo.surucuye_gore_getir("zeynep kaya")
    tarih_seferleri = depo.tarihe_gore_getir("2026-12-10")
    aralik_seferleri = depo.mesafe_araligina_gore_getir(15.0, 25.0)

    kontrol_et(
        len(arac_seferleri) == 2
        and len(surucu_seferleri) == 1
        and len(tarih_seferleri) == 2
        and len(aralik_seferleri) == 2,
        "Arac, surucu, tarih ve mesafe araligi filtreleri dogru calisti.",
        "Filtreleme metotlarinda beklenmeyen sonuc cikti.",
    )

    s1.durum = "aktif"
    aktif_arac_seferleri = depo.arac_ve_duruma_gore_getir("ARC-01", "aktif")
    kontrol_et(
        len(aktif_arac_seferleri) == 1 and aktif_arac_seferleri[0] is s1,
        "arac_ve_duruma_gore_getir beklenen seferi getirdi.",
        "arac_ve_duruma_gore_getir hatali sonuc verdi.",
    )

    sirali = depo.id_ye_gore_sirali_getir()
    ters_sirali = depo.id_ye_gore_sirali_getir(True)
    kontrol_et(
        sirali[0].sefer_id == "S-01" and ters_sirali[0].sefer_id == "S-03",
        "id_ye_gore_sirali_getir artan ve azalan siralamada dogru calisti.",
        "id_ye_gore_sirali_getir beklenen sirayi vermedi.",
    )

    toplam_km = depo.toplam_mesafe_km()
    ortalama_km = depo.ortalama_mesafe_km()
    kontrol_et(
        toplam_km == 70.0 and ortalama_km == 23.33,
        "toplam_mesafe_km (70.0) ve ortalama_mesafe_km (23.33) dogru.",
        "Mesafe toplama veya ortalama hesabi hatali.",
    )

    silindi = depo.id_ile_sil("S-02")
    kontrol_et(
        silindi and depo.sefer_sayisi() == 2,
        "id_ile_sil kaydi sildi ve sefer sayisi 2 oldu.",
        "id_ile_sil beklenen sonucu vermedi.",
    )

    silme_hata = False
    try:
        depo.id_ile_sil("S-02")
    except SeferHatasi:
        silme_hata = True
    kontrol_et(
        silme_hata,
        "Olmayan sefer silinmeye calisildiginda SeferHatasi firlatildi.",
        "Olmayan sefer silinmeye calisildiginda SeferHatasi firlatilmadi.",
    )

    depo.temizle()
    kontrol_et(
        depo.sefer_sayisi() == 0 and depo.ortalama_mesafe_km() == 0.0,
        "temizle metodu depoyu bosaltti ve ortalama 0.0 dondu.",
        "temizle sonrasi depo durumu beklenen gibi degil.",
    )


def test_sefer_servisi_islemleri():
    print("\n--- SeferServisi Islem Testleri ---")

    depo = SeferDeposu()
    servis = SeferServisi(depo)

    t_sefer = TeslimatSeferi("SRV-1", "ARC-10", "Can Yildiz", 20.0, "2026-12-10", 30.0, 2)
    y_sefer = YolcuSeferi("SRV-2", "ARC-10", "Can Yildiz", 25.0, "2026-12-10", 10, False)
    h_sefer = HizmetSeferi("SRV-3", "ARC-20", "Ece Aydin", 15.0, "2026-12-10", "bakim", 30)

    servis.sefer_olustur(t_sefer)
    servis.sefer_olustur(y_sefer)
    servis.sefer_olustur(h_sefer)

    kontrol_et(
        servis.depo.sefer_sayisi() == 3,
        "SeferServisi uzerinden 3 sefer kaydedildi.",
        "SeferServisi sefer kaydetme sayisi hatali.",
    )

    servis.seferi_baslat("SRV-1")
    kontrol_et(
        t_sefer.durum == "aktif",
        "seferi_baslat seferi aktif duruma gecirdi.",
        "seferi_baslat beklenen durumu atamadi.",
    )

    erken_tamamlama_hata = False
    try:
        servis.seferi_tamamla("SRV-2")
    except SeferHatasi:
        erken_tamamlama_hata = True
    kontrol_et(
        erken_tamamlama_hata,
        "planlandi durumundaki sefer tamamlanmaya calisildiginda hata verdi.",
        "planlandi durumundaki sefer tamamlanmaya calisildiginda hata vermedi.",
    )

    servis.seferi_tamamla("SRV-1")
    servis.seferi_iptal_et("SRV-3")
    kontrol_et(
        t_sefer.durum == "tamamlandi" and h_sefer.durum == "iptal_edildi",
        "seferi_tamamla ve seferi_iptal_et durumlari dogru guncelledi.",
        "Durum guncelleme metotlarinda hata var.",
    )

    servis.surucu_degistir("SRV-2", "Deniz Kara")
    servis.mesafe_guncelle("SRV-2", 30.0)
    kontrol_et(
        y_sefer.surucu_adi == "Deniz Kara" and y_sefer.mesafe_km == 30.0,
        "surucu_degistir ve mesafe_guncelle degerleri guncelledi.",
        "surucu_degistir veya mesafe_guncelle beklenen sonucu vermedi.",
    )

    toplam_kwh = servis.toplam_batarya_tuketimi()
    toplam_dk = servis.toplam_tahmini_sure()
    kontrol_et(
        toplam_kwh > 0 and toplam_dk > 0,
        "Servis toplam batarya ve sure hesaplari pozitif deger uretti.",
        "Servis toplam hesaplamalari hatali.",
    )

    arac_ozeti = servis.arac_performans_ozeti("ARC-10")
    surucu_ozeti = servis.surucu_performans_ozeti("Deniz Kara")
    kontrol_et(
        arac_ozeti["sefer_sayisi"] == 2 and surucu_ozeti["sefer_sayisi"] == 1,
        "Arac ve surucu performans ozetleri dogru hesaplandi.",
        "Performans ozetlerinde sayi uyusmazligi var.",
    )

    gruplar = servis.ture_gore_grupla()
    gruplar_tamam = (
        len(gruplar["teslimat"]) == 1
        and len(gruplar["yolcu"]) == 1
        and len(gruplar["hizmet"]) == 1
    )
    kontrol_et(
        gruplar_tamam,
        "ture_gore_grupla seferleri teslimat, yolcu ve hizmet olarak ayirdi.",
        "ture_gore_grupla beklenen gruplari olusturmadi.",
    )

    olmayan_id_hata = False
    try:
        servis.seferi_baslat("YOK-ID")
    except SeferHatasi:
        olmayan_id_hata = True
    kontrol_et(
        olmayan_id_hata,
        "Olmayan sefer ID icin SeferHatasi firlatildi.",
        "Olmayan sefer ID icin SeferHatasi firlatilmadi.",
    )

    gecersiz_depo_hata = False
    try:
        SeferServisi(None)
    except SeferHatasi:
        gecersiz_depo_hata = True
    kontrol_et(
        gecersiz_depo_hata,
        "Gecersiz depo ile SeferServisi olusturulurken hata firlatildi.",
        "Gecersiz depo ile SeferServisi olusturulurken hata vermedi.",
    )


def test_depo_bos_mu():
    print("\n--- Depo Bos Kontrol Testi ---")

    depo = SeferDeposu()
    kontrol_et(
        depo.bos_mu(),
        "Bos depo bos_mu() icin True dondurdu.",
        "Bos depo bos_mu() icin True dondurmedi.",
    )

    depo.ekle(TeslimatSeferi("B-1", "ARC-01", "Ali Veli", 10.0, "2026-12-10", 5.0, 1))
    kontrol_et(
        not depo.bos_mu(),
        "Dolu depo bos_mu() icin False dondurdu.",
        "Dolu depo bos_mu() icin False dondurmedi.",
    )


def tum_testleri_calistir():
    global basarili_sayisi
    global hatali_sayisi
    basarili_sayisi = 0
    hatali_sayisi = 0

    test_sefer_temeli_yapisi()
    test_sefer_temeli_hatali_alanlar()
    test_teslimat_seferi_islemleri()
    test_yolcu_seferi_islemleri()
    test_hizmet_seferi_islemleri()
    test_sefer_deposu_islemleri()
    test_sefer_servisi_islemleri()
    test_depo_bos_mu()

    print("\n========================================")
    print("TOPLAM BASARILI KONTROL:", basarili_sayisi)
    print("TOPLAM HATALI KONTROL :", hatali_sayisi)
    print("========================================")


if __name__ == "__main__":
    tum_testleri_calistir()