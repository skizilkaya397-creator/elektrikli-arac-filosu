from app.modules.module_3.base import GECERLI_DURUMLAR, IZINLI_GECISLER, SeferHatasi, SeferTemeli
from app.modules.module_3.demo import demo_calistir, hatali_senaryolari_calistir, sefer_bilgisi_yazdir
from app.modules.module_3.implementations import HizmetSeferi, SeferServisi, TeslimatSeferi, YolcuSeferi
from app.modules.module_3.repository import SeferDeposu

basarili_test = 0
basarisiz_test = 0


def _test_basarili():
    global basarili_test
    print("Test başarılı")
    basarili_test += 1


def _test_basarisiz(aciklama=""):
    global basarisiz_test
    if aciklama:
        print("Test başarısız -", aciklama)
    else:
        print("Test başarısız")
    basarisiz_test += 1


def _hatali_girdi_listesi_testi(alan_adi, hatali_degerler, sefer_uretici):
    for deger in hatali_degerler:
        try:
            sefer_uretici(deger)
            _test_basarisiz(f"Gecersiz {alan_adi} kabul edildi: {deger!r}")
        except SeferHatasi:
            _test_basarili()
        except Exception as hata:
            _test_basarisiz(str(hata))


def _teslimat_hatali_id(deger):
    return TeslimatSeferi(deger, "ARC-01", "Ali", 10.0, "2026-12-11", 5.0)


def _teslimat_hatali_arac(deger):
    return TeslimatSeferi("SFR-01", deger, "Ali", 10.0, "2026-12-11", 5.0)


def _teslimat_hatali_surucu(deger):
    return TeslimatSeferi("SFR-01", "ARC-01", deger, 10.0, "2026-12-11", 5.0)


def _teslimat_hatali_mesafe(deger):
    return TeslimatSeferi("SFR-01", "ARC-01", "Ali", deger, "2026-12-11", 5.0)


def _teslimat_hatali_tarih(deger):
    return TeslimatSeferi("SFR-01", "ARC-01", "Ali", 10.0, deger, 5.0)


def _teslimat_hatali_durum(deger):
    return TeslimatSeferi("SFR-01", "ARC-01", "Ali", 10.0, "2026-12-11", 5.0, durum=deger)


def _temel_ve_durum_testleri():
    try:
        SeferTemeli("SFR-900", "ARC-01", "Ali Veli", 15.0, "2026-12-11")
        _test_basarisiz("Soyut sinif uretilmemeliydi")
    except TypeError:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        sefer = TeslimatSeferi("  SFR-010  ", "  ARC-05  ", "  Ayse Kara  ", 15.0, "2026-12-11", 12.5, 1)
        if (
            sefer.sefer_id == "SFR-010"
            and sefer.arac_id == "ARC-05"
            and sefer.surucu_adi == "Ayse Kara"
            and sefer.durum == "planlandi"
        ):
            _test_basarili()
        else:
            _test_basarisiz("Alan degerleri beklenen sekilde temizlenmedi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    _hatali_girdi_listesi_testi("sefer_id", ["", "   ", None, 123, False, True], _teslimat_hatali_id)
    _hatali_girdi_listesi_testi("arac_id", ["", "   ", None, 45, True, False], _teslimat_hatali_arac)
    _hatali_girdi_listesi_testi("surucu_adi", ["", "   ", None, 99, True, False], _teslimat_hatali_surucu)
    _hatali_girdi_listesi_testi(
        "mesafe_km",
        [0, -1, -24.5, False, True, "20", None, float("nan"), float("inf")],
        _teslimat_hatali_mesafe,
    )
    _hatali_girdi_listesi_testi("sefer_tarihi", [None, "", "   "], _teslimat_hatali_tarih)
    _hatali_girdi_listesi_testi("durum", ["beklemede", "bitti", "", None, 123, True], _teslimat_hatali_durum)

    try:
        s_akis = TeslimatSeferi("SFR-A1", "ARC-01", "Ali", 10.0, "2026-12-11", 5.0)
        s_akis.durum = "aktif"
        s_akis.durum = "tamamlandi"
        if s_akis.durum == "tamamlandi":
            _test_basarili()
        else:
            _test_basarisiz("planlandi -> aktif -> tamamlandi gecisi basarisiz")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        s_iptal = TeslimatSeferi("SFR-A2", "ARC-01", "Ali", 10.0, "2026-12-11", 5.0)
        s_iptal.durum = "iptal_edildi"
        if s_iptal.durum == "iptal_edildi":
            _test_basarili()
        else:
            _test_basarisiz("planlandi -> iptal_edildi gecisi basarisiz")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        s_gecersiz = TeslimatSeferi("SFR-G1", "ARC-01", "Ali", 10.0, "2026-12-11", 5.0)
        s_gecersiz.durum = "tamamlandi"
        _test_basarisiz("planlandi durumundan dogrudan tamamlandi gecisine izin verilmemeli")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        s_tamam = TeslimatSeferi("SFR-T1", "ARC-01", "Ali", 10.0, "2026-12-11", 5.0)
        s_tamam.durum = "aktif"
        s_tamam.durum = "tamamlandi"
        s_tamam.durum = "aktif"
        _test_basarisiz("tamamlandi durumundan cikisa izin verilmemeli")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        s_ozet = TeslimatSeferi("SFR-O1", "ARC-01", "Ahmet Yilmaz", 20.0, "2026-12-11", 10.0, 2)
        ozet = s_ozet.ozet_bilgi()
        if (
            "SFR-O1" in ozet
            and "ARC-01" in ozet
            and "Ahmet Yilmaz" in ozet
            and "20.0 km" in ozet
            and "planlandi" in ozet
            and len(GECERLI_DURUMLAR) == 4
            and len(IZINLI_GECISLER) == 4
        ):
            _test_basarili()
        else:
            _test_basarisiz("ozet_bilgi beklenen alanlari icermiyor")
    except Exception as hata:
        _test_basarisiz(str(hata))


def _sefer_turleri_testleri():
    try:
        teslimat = TeslimatSeferi("T-1", "ARC-01", "Mehmet", 24.0, "2026-12-11", 45.0, 3)
        batarya = teslimat.batarya_tuketimi_hesapla()
        sure = teslimat.tahmini_sure_dakika()
        teslimat.durak_ekle(2)
        if batarya > 0 and sure > 0 and teslimat.durak_sayisi == 5:
            _test_basarili()
        else:
            _test_basarisiz("TeslimatSeferi hesaplari veya durak_ekle hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        t_hata = TeslimatSeferi("T-2", "ARC-01", "Mehmet", 10.0, "2026-12-11", 20.0, 1)
        t_hata.paket_agirligi_kg = -5
        _test_basarisiz("Negatif paket_agirligi_kg kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        t_hata2 = TeslimatSeferi("T-3", "ARC-01", "Mehmet", 10.0, "2026-12-11", 20.0, 1)
        t_hata2.durak_ekle(0)
        _test_basarisiz("Sifir durak_ekle kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        yolcu_kapali = YolcuSeferi("Y-1", "ARC-02", "Zeynep", 30.0, "2026-12-11", 10, klima_acik=False)
        yolcu_acik = YolcuSeferi("Y-2", "ARC-02", "Zeynep", 30.0, "2026-12-11", 10, klima_acik=True)
        batarya_kapali = yolcu_kapali.batarya_tuketimi_hesapla()
        batarya_acik = yolcu_acik.batarya_tuketimi_hesapla()
        sure_acik = yolcu_acik.tahmini_sure_dakika()
        yolcu_kapali.yolcu_ekle(3)
        if (
            batarya_kapali > 0
            and batarya_acik > batarya_kapali
            and sure_acik > 0
            and yolcu_kapali.yolcu_sayisi == 13
        ):
            _test_basarili()
        else:
            _test_basarisiz("YolcuSeferi hesaplari veya yolcu_ekle hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        y_hata = YolcuSeferi("Y-3", "ARC-02", "Zeynep", 20.0, "2026-12-11", 8, klima_acik=False)
        y_hata.klima_acik = "evet"
        _test_basarisiz("Gecersiz klima_acik kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        y_hata2 = YolcuSeferi("Y-4", "ARC-02", "Zeynep", 20.0, "2026-12-11", 8, klima_acik=False)
        y_hata2.yolcu_sayisi = 0
        _test_basarisiz("Sifir yolcu_sayisi kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        hizmet = HizmetSeferi("H-1", "ARC-03", "Murat", 40.0, "2026-12-11", "bakim", 30)
        batarya = hizmet.batarya_tuketimi_hesapla()
        sure = hizmet.tahmini_sure_dakika()
        yeni_sure = hizmet.saha_suresi_artir(15.5)
        if hizmet.hizmet_turu == "bakim" and batarya > 0 and sure > 0 and yeni_sure == 45.5:
            _test_basarili()
        else:
            _test_basarisiz("HizmetSeferi hesaplari veya saha_suresi_artir hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        h_hata = HizmetSeferi("H-2", "ARC-03", "Murat", 20.0, "2026-12-11", "kontrol", 20)
        h_hata.hizmet_turu = "   "
        _test_basarisiz("Bos hizmet_turu kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        h_hata2 = HizmetSeferi("H-3", "ARC-03", "Murat", 20.0, "2026-12-11", "kontrol", 20)
        h_hata2.saha_suresi_artir(-10)
        _test_basarisiz("Negatif ek_dakika kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))


def _depo_testleri():
    depo = SeferDeposu()
    d1 = TeslimatSeferi("SFR-2", "ARC-01", "Ahmet Yilmaz", 10.0, "2026-12-11", 20.0, 2)
    d2 = YolcuSeferi("SFR-10", "ARC-02", "Zeynep Kaya", 25.0, "2026-12-11", 12, True)
    d3 = HizmetSeferi("SFR-1", "ARC-01", "ahmet yilmaz", 35.0, "2026-12-12", "onarim", 45)

    try:
        depo.ekle(d1)
        depo.ekle(d2)
        depo.ekle(d3)
        if depo.sefer_sayisi() == 3 and len(depo.tumunu_getir()) == 3:
            _test_basarili()
        else:
            _test_basarisiz("Depo kayit sayisi uyusmuyor")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo_hata = SeferDeposu()
        depo_hata.ekle("gecersiz_nesne")
        _test_basarisiz("Depoya gecersiz nesne eklenmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo_mukerrer = SeferDeposu()
        k1 = TeslimatSeferi("SFR-2", "ARC-01", "Ahmet Yilmaz", 10.0, "2026-12-11", 20.0, 2)
        k2 = TeslimatSeferi("SFR-2", "ARC-03", "Baska Surucu", 12.0, "2026-12-11", 10.0, 1)
        depo_mukerrer.ekle(k1)
        depo_mukerrer.ekle(k2)
        _test_basarisiz("Mukerrer sefer_id kabul edilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        bulunan = depo.id_ile_bul("  SFR-10  ")
        olmayan = depo.id_ile_bul("YOK-999")
        silindi = depo.id_ile_sil("SFR-10")
        if bulunan is d2 and olmayan is None and silindi is True and depo.sefer_sayisi() == 2:
            _test_basarili()
        else:
            _test_basarisiz("id_ile_bul veya id_ile_sil beklenen sonucu vermedi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.id_ile_sil("SFR-10")
        _test_basarisiz("Olmayan kayit silindiginde SeferHatasi bekleniyordu")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        d1.durum = "aktif"
        arac_listesi = depo.araca_gore_getir("ARC-01")
        surucu_listesi = depo.surucuye_gore_getir("AHMET YILMAZ")
        tarih_listesi = depo.tarihe_gore_getir("2026-12-11")
        aralik_listesi = depo.tarih_araligina_gore_getir("2026-12-11", "2026-12-12")
        aktifler = depo.duruma_gore_getir("aktif")
        arac_aktif = depo.arac_ve_duruma_gore_getir("ARC-01", "aktif")
        if (
            len(arac_listesi) == 2
            and len(surucu_listesi) == 2
            and len(tarih_listesi) == 1
            and len(aralik_listesi) == 2
            and len(aktifler) == 1
            and len(arac_aktif) == 1
        ):
            _test_basarili()
        else:
            _test_basarisiz("Filtreleme metotlari beklenen sayilari donmedi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.duruma_gore_getir("tanimsiz")
        _test_basarisiz("Gecersiz durum filtresi hata firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        aralik_sonucu = depo.mesafe_araligina_gore_getir(10, 35)
        if (
            len(aralik_sonucu) == 2
            and depo.toplam_mesafe_km() == 45.0
            and depo.ortalama_mesafe_km() == 22.5
        ):
            _test_basarili()
        else:
            _test_basarisiz("Mesafe araligi, toplam veya ortalama hesaplamasi hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.mesafe_araligina_gore_getir(30, 10)
        _test_basarisiz("min_km > max_km hatasi firlatilmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        ozet_durum = depo.durum_ozeti()
        artan = [s.sefer_id for s in depo.id_ye_gore_sirali_getir(azalan=False)]
        azalan = [s.sefer_id for s in depo.id_ye_gore_sirali_getir(azalan=True)]
        if (
            ozet_durum["aktif"] == 1
            and ozet_durum["planlandi"] == 1
            and artan == ["SFR-1", "SFR-2"]
            and azalan == ["SFR-2", "SFR-1"]
        ):
            _test_basarili()
        else:
            _test_basarisiz("Durum ozeti veya siralama sonucu hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.temizle()
        if depo.sefer_sayisi() == 0 and depo.ortalama_mesafe_km() == 0.0:
            _test_basarili()
        else:
            _test_basarisiz("Depo temizleme sonrasi degerler sifirlanmadi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        gecersiz_id_sonucu = depo.id_ile_bul(123)
        if gecersiz_id_sonucu is None:
            _test_basarili()
        else:
            _test_basarisiz("Sayisal id_ile_bul None donmeliydi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.surucuye_gore_getir("")
        _test_basarisiz("Bos surucu_adi filtresi hata firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        depo.arac_ve_duruma_gore_getir("ARC-01", "gecersiz_durum")
        _test_basarisiz("arac_ve_duruma_gore_getir gecersiz durum hatasi firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))


def _servis_ve_demo_testleri():
    servis_depo = SeferDeposu()
    servis = SeferServisi(servis_depo)
    t_srv = TeslimatSeferi("SR-1", "ARC-01", "Can Oz", 20.0, "2026-12-11", 30.0, 2)
    y_srv = YolcuSeferi("SR-2", "ARC-02", "Ece Nur", 15.0, "2026-12-11", 8, False)
    h_srv = HizmetSeferi("SR-3", "ARC-01", "Can Oz", 10.0, "2026-12-11", "bakim", 30)

    try:
        servis.sefer_olustur(t_srv)
        servis.sefer_olustur(y_srv)
        servis.sefer_olustur(h_srv)
        servis.seferi_baslat("SR-1")
        servis.seferi_tamamla("SR-1")
        servis.seferi_iptal_et("SR-2")
        servis.surucu_degistir("SR-2", "Yeni Surucu")
        servis.mesafe_guncelle("SR-2", 22.0)
        if (
            servis_depo.sefer_sayisi() == 3
            and t_srv.durum == "tamamlandi"
            and y_srv.durum == "iptal_edildi"
            and y_srv.surucu_adi == "Yeni Surucu"
            and y_srv.mesafe_km == 22.0
        ):
            _test_basarili()
        else:
            _test_basarisiz("SeferServisi islemleri beklenen sonucu vermedi")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        SeferServisi(None)
        _test_basarisiz("None depo ile servis olusturulmamaliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        servis.seferi_getir_veya_hata("OLMAYAN-ID")
        _test_basarisiz("Olmayan sefer ID hatasi firlatilmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        servis.seferi_tamamla("SR-2")
        _test_basarisiz("iptal_edildi sefer tamamlanmamaliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        toplam_batarya = servis.toplam_batarya_tuketimi()
        toplam_sure = servis.toplam_tahmini_sure()
        arac_ozet = servis.arac_performans_ozeti("ARC-01")
        surucu_ozet = servis.surucu_performans_ozeti("Can Oz")
        tarih_rapor = servis.tarih_araligi_raporu("2026-12-11", "2026-12-11")
        gruplar = servis.ture_gore_grupla()
        if (
            toplam_batarya > 0
            and toplam_sure > 0
            and arac_ozet["sefer_sayisi"] == 2
            and surucu_ozet["sefer_sayisi"] == 2
            and tarih_rapor["sefer_sayisi"] == 3
            and len(gruplar["teslimat"]) == 1
            and len(gruplar["yolcu"]) == 1
            and len(gruplar["hizmet"]) == 1
        ):
            _test_basarili()
        else:
            _test_basarisiz("Servis performans ozetleri veya gruplama hatali")
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        sefer_bilgisi_yazdir(t_srv)
        hatali_senaryolari_calistir(servis_depo, t_srv)
        demo_calistir()
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        test_teslimat = TeslimatSeferi("T-EK", "ARC-01", "Mehmet", 15.0, "2026-12-11", 25.0, 1)
        test_teslimat.durak_ekle(1.5)
        _test_basarisiz("Ondalikli durak_ekle hata firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        test_yolcu = YolcuSeferi("Y-EK", "ARC-02", "Zeynep", 15.0, "2026-12-11", 5, False)
        test_yolcu.yolcu_ekle(-2)
        _test_basarisiz("Negatif yolcu_ekle hata firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        test_hizmet = HizmetSeferi("H-EK", "ARC-03", "Murat", 15.0, "2026-12-11", "bakim", 20)
        test_hizmet.saha_suresi_artir(0)
        _test_basarisiz("Sifir saha_suresi_artir hata firlatmadi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        servis.seferi_baslat("YOK-ID")
        _test_basarisiz("Olmayan sefer baslatilmamaliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        servis.surucu_degistir("YOK-ID", "Ali")
        _test_basarisiz("Olmayan seferin surucusu degistirilmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))

    try:
        servis.mesafe_guncelle("YOK-ID", 12.0)
        _test_basarisiz("Olmayan seferin mesafesi guncellenmemeliydi")
    except SeferHatasi:
        _test_basarili()
    except Exception as hata:
        _test_basarisiz(str(hata))


def tum_testleri_calistir():
    _temel_ve_durum_testleri()
    _sefer_turleri_testleri()
    _depo_testleri()
    _servis_ve_demo_testleri()
    print("-----------Test Raporu----------")
    print("Başarılı test:", basarili_test)
    print("Başarısız test:", basarisiz_test)


if __name__ == "__main__":
    tum_testleri_calistir()