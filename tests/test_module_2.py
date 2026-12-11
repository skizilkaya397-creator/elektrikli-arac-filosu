from datetime import datetime
from app.modules.module_2.base import SarjOturumuTemel
from app.modules.module_2.demo import demo_calistir
from app.modules.module_2.implementations import (
    GunesEnerjiliSarjOturumu,
    HizliSarjOturumu,
    SarjOturumuServisi,
    YavasSarjOturumu,
)
from app.modules.module_2.repository import SarjOturumuRepository

basarili_test = 0
basarisiz_test = 0


def _basarili():
    global basarili_test
    print("Test başarılı")
    basarili_test += 1


def _basarisiz(mesaj=""):
    global basarisiz_test
    if mesaj:
        print("Test başarısız -", mesaj)
    else:
        print("Test başarısız")
    basarisiz_test += 1


# Sarj oturumu olusturma ve dogrulama kurallarini test eder.
def _oturum_olusturma_ve_dogrulama_testleri():
    try:
        oturum = YavasSarjOturumu(
            "OT001", "ARC-01", "Hitit Şarj İstasyonu",
            datetime(2026, 12, 6, 14, 0), 20, 80, 60, 11, 3.5, True
        )
        if oturum.oturum_id == "OT001" and oturum.arac_id == "ARC-01" and oturum.durum == "planlandi":
            _basarili()
        else:
            _basarisiz("Oturum ozellikleri hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        SarjOturumuTemel(
            "OT-SOYUT", "ARC-01", "Merkez",
            datetime.now(), 20, 80, 60, 11, 3.5
        )
        _basarisiz("Soyut sinif orneklenmemeliydi")
    except TypeError:
        _basarili()
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        YavasSarjOturumu(
            "OT002", "ARC-02", "Hitit Şarj İstasyonu",
            datetime.now(), 20, 10, 60, 11, 3.5, True
        )
        _basarisiz("Hedef seviyesi baslangictan kucuk olmamaliydi")
    except ValueError:
        _basarili()
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        YavasSarjOturumu(
            "OT-ESIT", "ARC-02", "Hitit Şarj İstasyonu",
            datetime.now(), 50, 50, 60, 11, 3.5, True
        )
        _basarisiz("Hedef seviyesi baslangica esit olmamaliydi")
    except ValueError:
        _basarili()
    except Exception as hata:
        _basarisiz(str(hata))

    for hatali_id in ("", "   ", 123, None):
        try:
            YavasSarjOturumu(
                hatali_id, "ARC-01", "Istasyon",
                datetime.now(), 20, 80, 60, 11, 3.5, False
            )
            _basarisiz("Gecersiz oturum_id kabul edildi")
        except ValueError:
            _basarili()

    for hatali_arac in ("", "   ", 45, None):
        try:
            YavasSarjOturumu(
                "OT-ID", hatali_arac, "Istasyon",
                datetime.now(), 20, 80, 60, 11, 3.5, False
            )
            _basarisiz("Gecersiz arac_id kabul edildi")
        except ValueError:
            _basarili()

    try:
        YavasSarjOturumu(
            "OT-TARIH", "ARC-01", "Istasyon",
            "2026-12-06", 20, 80, 60, 11, 3.5, False
        )
        _basarisiz("Metin tarih kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        YavasSarjOturumu(
            "OT-KAP", "ARC-01", "Istasyon",
            datetime.now(), 20, 80, -60, 11, 3.5, False
        )
        _basarisiz("Negatif kapasite kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        YavasSarjOturumu(
            "OT-GUC", "ARC-01", "Istasyon",
            datetime.now(), 20, 80, 60, 0, 3.5, False
        )
        _basarisiz("Sifir sarj gucu kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        YavasSarjOturumu(
            "OT-FIYAT", "ARC-01", "Istasyon",
            datetime.now(), 20, 80, 60, 11, -1.5, False
        )
        _basarisiz("Negatif birim fiyat kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        hizli_oturum = HizliSarjOturumu("OT010", "ARC-10", "Merkez İstasyon", datetime.now(), 30, 80, 80, 100, 3.5, 20)
        hizli_oturum.ek_hizmet = -10
        _basarisiz("Negatif ek hizmet bedeli kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        gunes_oturum = GunesEnerjiliSarjOturumu("OT011", "ARC-11", "Güneş İstasyonu", datetime.now(), 10, 90, 70, 22, 3.5, 60)
        gunes_oturum.gunes_enerjisi_orani = 120
        _basarisiz("100 ustu gunes orani kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        gunes_neg = GunesEnerjiliSarjOturumu("OT011B", "ARC-11", "Güneş İstasyonu", datetime.now(), 10, 90, 70, 22, 3.5, 60)
        gunes_neg.gunes_enerjisi_orani = -5
        _basarisiz("Negatif gunes orani kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        gunes_tip = GunesEnerjiliSarjOturumu("OT011C", "ARC-11", "Güneş İstasyonu", datetime.now(), 10, 90, 70, 22, 3.5, 60)
        gunes_tip.gunes_enerjisi_orani = "altmis"
        _basarisiz("Metin gunes orani kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        yavas_oturum = YavasSarjOturumu("OT012", "ARC-12", "Hitit İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        yavas_oturum.gece_tarifesi = "evet"
        _basarisiz("Metin gece_tarifesi kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        o_setter = YavasSarjOturumu("OT013", "ARC-13", "Hitit İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_setter.baslangic_seviyesi = 30
        o_setter.hedef_seviye = 90
        o_setter.istasyon_adi = "  Yeni Istasyon  "
        o_setter.batarya_kapasitesi = 75
        o_setter.sarj_gucu = 22
        o_setter.birim_fiyat = 4.0
        if (
            o_setter.baslangic_seviyesi == 30
            and o_setter.hedef_seviye == 90
            and o_setter.istasyon_adi == "Yeni Istasyon"
            and o_setter.batarya_kapasitesi == 75
            and o_setter.sarj_gucu == 22
            and o_setter.birim_fiyat == 4.0
        ):
            _basarili()
        else:
            _basarisiz("Property guncellemeleri hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        o_setter_hata = YavasSarjOturumu("OT014", "ARC-14", "Hitit İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_setter_hata.baslangic_seviyesi = 85
        _basarisiz("Baslangic hedefi gecmemeliydi")
    except ValueError:
        _basarili()

    try:
        o_hedef_hata = YavasSarjOturumu("OT015", "ARC-15", "Hitit İstasyonu", datetime.now(), 40, 80, 60, 11, 3.5, True)
        o_hedef_hata.hedef_seviye = 35
        _basarisiz("Hedef baslangicin altina dusmemeliydi")
    except ValueError:
        _basarili()

    try:
        o_ist_hata = YavasSarjOturumu("OT016", "ARC-16", "Hitit İstasyonu", datetime.now(), 40, 80, 60, 11, 3.5, True)
        o_ist_hata.istasyon_adi = "   "
        _basarisiz("Bos istasyon adi kabul edilmemeliydi")
    except ValueError:
        _basarili()


# Durum gecisleri ve statik/sinif yardimci metotlarini test eder.
def _durum_ve_maliyet_testleri():
    try:
        oturum = YavasSarjOturumu("OT-D1", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        oturum.oturumu_baslat()
        if oturum.durum == "sarj_ediliyor":
            _basarili()
        else:
            _basarisiz("Oturum baslatilamadi")
        oturum.oturumu_tamamla()
        if oturum.durum == "tamamlandi":
            _basarili()
        else:
            _basarisiz("Oturum tamamlanamadi")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        o_gecersiz = YavasSarjOturumu("OT-D2", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_gecersiz.oturumu_tamamla()
        _basarisiz("Baslamayan oturum tamamlanmamaliydi")
    except ValueError:
        _basarili()

    try:
        o_tekrar_baslat = YavasSarjOturumu("OT-D2B", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_tekrar_baslat.oturumu_baslat()
        o_tekrar_baslat.oturumu_baslat()
        _basarisiz("Zaten baslamis oturum tekrar baslatilmamaliydi")
    except ValueError:
        _basarili()

    try:
        o_sifirla = YavasSarjOturumu("OT-D3", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_sifirla.oturumu_iptal_et()
        o_sifirla.oturum_durumunu_sifirla()
        if o_sifirla.durum == "planlandi":
            _basarili()
        else:
            _basarisiz("Oturum sifirlanamadi")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        o_aktif_sifirla = YavasSarjOturumu("OT-D4", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_aktif_sifirla.oturumu_baslat()
        o_aktif_sifirla.oturum_durumunu_sifirla()
        _basarisiz("Sarj edilen oturum sifirlanmamaliydi")
    except ValueError:
        _basarili()

    try:
        o_tamam_iptal = YavasSarjOturumu("OT-D5", "ARC-01", "Hitit Şarj İstasyonu", datetime.now(), 20, 80, 60, 11, 3.5, True)
        o_tamam_iptal.oturumu_baslat()
        o_tamam_iptal.oturumu_tamamla()
        o_tamam_iptal.oturumu_iptal_et()
        _basarisiz("Tamamlanan oturum iptal edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        yavas_gece = YavasSarjOturumu("OT-M1", "ARC-01", "Istasyon", datetime.now(), 20, 80, 60, 12, 3.5, True)
        yavas_gunduz = YavasSarjOturumu("OT-M2", "ARC-01", "Istasyon", datetime.now(), 20, 80, 60, 12, 3.5, False)
        if round(yavas_gece.maliyet_hesapla(), 2) == 113.4 and round(yavas_gunduz.maliyet_hesapla(), 2) == 126.0:
            _basarili()
        else:
            _basarisiz("Yavas sarj maliyet hesabi hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        hizli_oturum = HizliSarjOturumu("OT008", "ARC-08", "Merkez İstasyon", datetime.now(), 30, 80, 80, 100, 3.5, 20)
        if hizli_oturum.maliyet_hesapla() == 160 and hizli_oturum.sure_hesapla() == 24.0:
            _basarili()
        else:
            _basarisiz("Hizli sarj maliyet veya sure hesabi hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        gunes_oturumu = GunesEnerjiliSarjOturumu("OT009", "ARC-09", "Güneş İstasyonu", datetime.now(), 10, 90, 70, 22, 3.5, 60)
        gunes_tam = GunesEnerjiliSarjOturumu("OT009B", "ARC-09", "Güneş İstasyonu", datetime.now(), 10, 90, 70, 22, 3.5, 100)
        if round(gunes_oturumu.maliyet_hesapla(), 2) == 78.4 and gunes_tam.maliyet_hesapla() == 0.0:
            _basarili()
        else:
            _basarisiz("Gunes enerjili sarj maliyet hesabi hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        bilgi = gunes_oturumu.sarj_edilecek_enerji_bilgisi()
        ozet = gunes_oturumu.oturum_ozeti_getir()
        if (
            bilgi["enerji"] == 56.0
            and gunes_oturumu.kalan_batarya_seviyesi() == 90
            and gunes_oturumu.sarj_edilecek_yuzde() == 80
            and ozet["oturum_id"] == "OT009"
        ):
            _basarili()
        else:
            _basarisiz("Enerji veya ozet bilgisi hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        if (
            SarjOturumuTemel.durum_gecerli_mi("planlandi")
            and not SarjOturumuTemel.durum_gecerli_mi("ucuyor")
            and "tamamlandi" in SarjOturumuTemel.gecerli_durumlari_getir()
            and "planlandı" in SarjOturumuTemel.durum_aciklamasi_getir("planlandi")
            and SarjOturumuTemel.sayisal_mi(10.5)
            and not SarjOturumuTemel.sayisal_mi(True)
            and SarjOturumuTemel.enerji_hesapla(50, 20, 80) == 30.0
            and SarjOturumuTemel.maliyet_hesapla_genel(20, 4.0) == 80.0
        ):
            _basarili()
        else:
            _basarisiz("Sinif veya statik metotlar beklenen sonucu vermedi")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        SarjOturumuTemel.durum_aciklamasi_getir("gecersiz")
        _basarisiz("Gecersiz durum aciklamasi hata firlatmaliydi")
    except ValueError:
        _basarili()

    try:
        SarjOturumuTemel.maliyet_hesapla_genel(-5, 3.0)
        _basarisiz("Negatif enerji hata firlatmaliydi")
    except ValueError:
        _basarili()


# Repository ve servis katmani islemlerini test eder.
def _repository_ve_servis_testleri():
    repository = SarjOturumuRepository()
    servis = SarjOturumuServisi(repository)

    if (
        repository.en_yuksek_maliyetli_oturum() is None
        and repository.en_dusuk_maliyetli_oturum() is None
        and repository.ortalama_sarj_suresi() == 0
        and repository.en_cok_oturum_yapilan_arac() is None
        and repository.en_cok_kullanilan_istasyon() is None
    ):
        _basarili()
    else:
        _basarisiz("Bos repository varsayilan degerleri hatali")

    oturum1 = YavasSarjOturumu("AN001", "ARC-01", "Hitit İstasyonu", datetime(2026, 12, 6, 14, 0), 20, 80, 60, 11, 3.5, True)
    oturum2 = HizliSarjOturumu("AN002", "ARC-02", "Merkez İstasyon", datetime(2026, 12, 7, 15, 0), 30, 80, 80, 100, 3.5, 20)
    oturum3 = GunesEnerjiliSarjOturumu("AN003", "ARC-01", "Hitit İstasyonu", datetime(2026, 12, 8, 16, 0), 10, 90, 70, 22, 3.5, 60)

    try:
        eklenen = servis.oturum_planla(oturum1)
        servis.oturum_planla(oturum2)
        servis.oturum_planla(oturum3)
        if eklenen is oturum1 and repository.oturum_sayisi() == 3 and servis.oturum_var_mi("AN001"):
            _basarili()
        else:
            _basarisiz("Oturum planlama veya sayim hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        repository.oturum_ekle(oturum1)
        _basarisiz("Mukerrer oturum ID kabul edilmemeliydi")
    except ValueError:
        _basarili()

    try:
        repository.oturum_ekle("gecersiz")
        _basarisiz("Gecersiz nesne eklenmemeliydi")
    except TypeError:
        _basarili()

    try:
        servis.oturum_baslat("AN001")
        servis.oturum_tamamla("AN001")
        servis.oturum_iptal_et("AN002")
        servis.oturum_baslat("AN003")
        servis.oturum_tamamla("AN003")
        if oturum1.durum == "tamamlandi" and oturum2.durum == "iptal_edildi" and oturum3.durum == "tamamlandi":
            _basarili()
        else:
            _basarisiz("Servis durum gecisleri hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        ozet_bilgi = servis.oturum_bilgisi_getir("AN001")
        if (
            len(servis.arac_gecmisini_getir("ARC-01")) == 2
            and len(servis.arac_gecmisini_getir("ARC-999")) == 0
            and len(repository.duruma_gore_listele("tamamlandi")) == 2
            and len(repository.istasyona_gore_listele("Hitit İstasyonu")) == 2
            and len(repository.tarihe_gore_listele(datetime(2026, 12, 6))) == 1
            and ozet_bilgi["istasyon_adi"] == "Hitit İstasyonu"
        ):
            _basarili()
        else:
            _basarisiz("Repository filtreleme sonuclari hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        bulunanlar = repository.tarih_araligina_gore_listele(datetime(2026, 12, 6), datetime(2026, 12, 7, 23, 59))
        if len(bulunanlar) == 2:
            _basarili()
        else:
            _basarisiz("Tarih araligi filtresi hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        repository.tarih_araligina_gore_listele(datetime(2026, 12, 9), datetime(2026, 12, 6))
        _basarisiz("Ters tarih araligi hata firlatmaliydi")
    except ValueError:
        _basarili()

    try:
        arac_durum_ist = repository.araca_gore_durum_istatistikleri("ARC-01")
        if (
            round(repository.toplam_maliyet_hesapla(), 2) == 351.8
            and round(servis.arac_toplam_maliyet("ARC-01"), 2) == 191.8
            and round(servis.toplam_gelir(), 2) == 191.8
            and round(servis.arac_toplam_enerji("ARC-01"), 2) == 92.0
            and round(repository.tamamlanan_oturum_maliyeti(), 2) == 191.8
            and round(repository.tamamlanan_oturum_enerjisi(), 2) == 92.0
            and round(repository.istasyona_gore_toplam_maliyet("Hitit İstasyonu"), 2) == 191.8
            and round(repository.istasyona_gore_toplam_enerji("Hitit İstasyonu"), 2) == 92.0
            and repository.en_cok_oturum_yapilan_arac() == "ARC-01"
            and repository.en_cok_kullanilan_istasyon() == "Hitit İstasyonu"
            and repository.en_yuksek_maliyetli_oturum().oturum_id == "AN002"
            and repository.en_dusuk_maliyetli_oturum().oturum_id == "AN003"
            and "saat" in servis.sure_metni("AN001")
            and "dakika" in servis.sure_metni("AN002")
            and servis.durum_ozeti()["tamamlandi"] == 2
            and arac_durum_ist["tamamlandi"] == 2
            and repository.ortalama_sarj_suresi() > 0
        ):
            _basarili()
        else:
            _basarisiz("Maliyet veya istatistik analizleri hatali")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        repository.duruma_gore_listele("bilinmeyen")
        _basarisiz("Gecersiz durum filtresi hata firlatmaliydi")
    except ValueError:
        _basarili()

    try:
        repository.istasyona_gore_listele("")
        _basarisiz("Bos istasyon filtresi hata firlatmaliydi")
    except ValueError:
        _basarili()

    try:
        repository.tarihe_gore_listele("2026-12-06")
        _basarisiz("Metin tarih filtresi hata firlatmaliydi")
    except ValueError:
        _basarili()

    try:
        repository.oturum_sil("AN002")
        if repository.oturum_sayisi() == 2:
            _basarili()
        else:
            _basarisiz("Oturum silme hatali")
        repository.oturum_bul("AN002")
        _basarisiz("Silinen oturum bulunmamaliydi")
    except KeyError:
        _basarili()

    try:
        repository.tum_oturumlari_sil()
        if repository.oturum_sayisi() == 0:
            _basarili()
        else:
            _basarisiz("Tum oturumlar silinemedi")
    except Exception as hata:
        _basarisiz(str(hata))

    try:
        demo_calistir()
        _basarili()
    except Exception as hata:
        _basarisiz(str(hata))


def tum_testleri_calistir():
    _oturum_olusturma_ve_dogrulama_testleri()
    _durum_ve_maliyet_testleri()
    _repository_ve_servis_testleri()
    print("-----------Test Raporu----------")
    print("Başarılı test:", basarili_test)
    print("Başarısız test:", basarisiz_test)


if __name__ == "__main__":
    tum_testleri_calistir()
