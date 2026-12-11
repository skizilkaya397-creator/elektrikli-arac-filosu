from app.modules.module_1.base import AracTemel
from app.modules.module_1.implementations import (
    AracServisi,
    ElektrikliAraba,
    ElektrikliMinibus,
    ElektrikliVan,
)
from app.modules.module_1.repository import AracRepository



def ornek_araclar():
    return [
        ElektrikliAraba("ARC-01", "19ABC123", "Tesla Model 3", 75, 90, "kullanilabilir", 0.15, 5),
        ElektrikliVan("ARC-02", "19DEF456", "Ford E-Transit", 68, 65, "seferde", 0.22, 1200),
        ElektrikliMinibus("ARC-03", "19GHI789", "Mercedes eSprinter", 90, 80, "bakimda", 0.20, 16),
    ]


def test_arac_olusturma(araclar):
    print("--- Arac Olusturma Testi ---")
    for arac in araclar:
        try:
            if arac.arac_id and arac.plaka and arac.model:
                print(f"BASARILI: {type(arac).__name__} olusturuldu.")
            else:
                print(f"BASARISIZ: {type(arac).__name__} bilgileri hatali.")
        except Exception as hata:
            print(f"BASARISIZ: {hata}")


def test_gecersiz_arac_id(araclar):
    print("--- Gecersiz Arac ID Testi ---")
    for arac in araclar:
        for hatali_id in ("", "   ", -1, 123, None, True):
            try:
                arac.arac_id = hatali_id
                print(f"BASARISIZ: {type(arac).__name__} gecersiz ID kabul etti.")
            except (ValueError, TypeError):
                print(f"BASARILI: {type(arac).__name__} gecersiz ID reddedildi.")
            except Exception as hata:
                print(f"BEKLENMEYEN HATA: {hata}")


def test_gecersiz_batarya(araclar):
    print("--- Gecersiz Batarya Testi ---")
    for arac in araclar:
        for hatali_seviye in (-5, 120, "80", True, None):
            try:
                arac.batarya_seviyesi = hatali_seviye
                print(f"BASARISIZ: {type(arac).__name__} gecersiz bataryayi kabul etti.")
            except (ValueError, TypeError):
                print(f"BASARILI: {type(arac).__name__} gecersiz bataryayi reddetti.")
            except Exception as hata:
                print(f"BEKLENMEYEN HATA: {hata}")


def test_durum_degistirme(araclar):
    print("--- Durum Degistirme Testi ---")
    servis = AracServisi(araclar)
    for arac in araclar:
        try:
            servis.durum_degistir(arac.arac_id, "seferde")
            if arac.arac_durumu == "seferde":
                print(f"BASARILI: {type(arac).__name__} durumu degistirildi.")
            else:
                print(f"BASARISIZ: {type(arac).__name__} durumu degistirilemedi.")
        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_gecersiz_durum(araclar):
    print("--- Gecersiz Durum Testi ---")
    servis = AracServisi(araclar)
    try:
        servis.durum_degistir("ARC-01", "parkta")
        print("BASARISIZ: Gecersiz durum kabul edildi.")
    except ValueError:
        print("BASARILI: Gecersiz durum reddedildi.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_arac_guncelleme(araclar):
    print("--- Arac Guncelleme Testi ---")
    servis = AracServisi(araclar)
    try:
        servis.arac_guncelle("ARC-01", model="Yeni Tesla Model")
        arac = servis.arac_idye_gore_bul("ARC-01")
        if arac.model == "Yeni Tesla Model":
            print("BASARILI: Arac modeli guncellendi.")
        else:
            print("BASARISIZ: Arac modeli guncellenemedi.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_plaka_guncelleme(araclar):
    print("--- Plaka Guncelleme Testi ---")
    servis = AracServisi(araclar)
    try:
        servis.arac_guncelle("ARC-01", plaka="06ABC123")
        arac = servis.plakaya_gore_arac_bul("06ABC123")
        if arac is not None:
            print("BASARILI: Plaka guncellendi.")
        else:
            print("BASARISIZ: Plaka guncellenemedi.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")

    try:
        servis.arac_guncelle("ARC-01", plaka="19DEF456")
        print("BASARISIZ: Mukerrer plaka kabul edildi.")
    except ValueError:
        print("BASARILI: Mukerrer plaka engellendi.")


def test_arac_silme(araclar):
    print("--- Arac Silme Testi ---")
    servis = AracServisi(araclar)
    try:
        silinen = servis.arac_sil("ARC-03")
        if silinen.arac_id == "ARC-03" and servis.arac_idye_gore_bul("ARC-03") is None:
            print("BASARILI: Arac silindi.")
        else:
            print("BASARISIZ: Arac silinemedi.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_repository(araclar):
    print("--- Repository Testi ---")
    repository = AracRepository()
    test_listesi = []
    try:
        repository.arac_ekle(test_listesi, araclar[0])
        repository.arac_ekle(test_listesi, araclar[1])
        bulunan = repository.arac_idye_gore_bul(test_listesi, "ARC-01")
        if bulunan is araclar[0]:
            print("BASARILI: Arac eklendi ve ID ile bulundu.")
        else:
            print("BASARISIZ: Arac bulunamadi.")

        plaka_araci = repository.plakaya_gore_arac_bul(test_listesi, araclar[0].plaka)
        if plaka_araci is araclar[0]:
            print("BASARILI: Plakaya gore arac bulundu.")
        else:
            print("BASARISIZ: Plakaya gore arac bulunamadi.")

        durum_filtre = repository.duruma_gore_filtrele(test_listesi, araclar[0].arac_durumu)
        tur_filtre = repository.ture_gore_filtrele(test_listesi, "Elektrikli Araba")
        if len(durum_filtre) >= 1 and len(tur_filtre) == 1:
            print("BASARILI: Repository durum ve tur filtreleme calisiyor.")
        else:
            print("BASARISIZ: Repository filtreleme hatali.")

        kopya_liste = repository.tum_araclari_getir(test_listesi)
        if kopya_liste == test_listesi and kopya_liste is not test_listesi:
            print("BASARILI: Arac listesi kopya olarak getirildi.")
        else:
            print("BASARISIZ: Liste kopyalama islemi hatali.")

        if repository.arac_sayisini_getir(test_listesi) == 2:
            print("BASARILI: Repository arac sayisi dogru.")
        else:
            print("BASARISIZ: Repository arac sayisi hatali.")

        repository.arac_sil(test_listesi, "ARC-01")
        silinen = repository.arac_sil(test_listesi, "ARC-02")
        if silinen is araclar[1] and repository.depo_bos_mu(test_listesi):
            print("BASARILI: Araclar silindi ve depo bos.")
        else:
            print("BASARISIZ: Repository silme islemi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_lt_karsilastirma(araclar):
    print("--- Menzil Karsilastirma (__lt__) Testi ---")
    try:
        if araclar[1] < araclar[0]:
            print("BASARILI: __lt__ menzili karsilastiriyor.")
        else:
            print("BASARISIZ: __lt__ karsilastirmasi beklenen sonucu vermedi.")

        sirali = AracServisi(araclar).menzil_siralama()
        dogru_sira = True
        for i in range(len(sirali) - 1):
            if sirali[i + 1] < sirali[i]:
                dogru_sira = False
        if dogru_sira:
            print("BASARILI: Servis siralama yaparken __lt__ kullaniyor.")
        else:
            print("BASARISIZ: Menzil siralamasi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_arac_turleri(araclar):
    print("--- Arac Turleri Testi ---")
    beklenen_turler = ["Elektrikli Araba", "Elektrikli Van", "Elektrikli Minibüs"]
    for arac, beklenen in zip(araclar, beklenen_turler):
        try:
            if arac.arac_turu() == beklenen:
                print(f"BASARILI: {beklenen} turu dogru.")
            else:
                print(f"BASARISIZ: {beklenen} turu hatali.")
        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_menzil_hesaplama(araclar):
    print("--- Menzil Hesaplama Testi ---")
    for arac in araclar:
        try:
            menzil = arac.menzil_hesapla()
            if menzil > 0:
                print(f"BASARILI: {arac.plaka} menzili: {menzil}")
            else:
                print(f"BASARISIZ: {arac.plaka} menzili hatali.")
        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_batarya_hesaplamalari(araclar):
    print("--- Batarya Hesaplama Testi ---")
    for arac in araclar:
        try:
            enerji = arac.mevcut_enerji()
            tuketim = arac.batarya_tuketilen(100)
            kalan = arac.kalan_batarya_seviyesi(100)
            if enerji >= 0 and tuketim >= 0 and 0 <= kalan <= 100:
                print(f"BASARILI: {arac.plaka} batarya hesaplamalari dogru.")
            else:
                print(f"BASARISIZ: {arac.plaka} batarya hesaplamalari hatali.")
        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_enerji_tuket_metodu():
    print("--- Enerji Tuket (kWh) Testi ---")
    arac = ElektrikliAraba("ARC-99", "34XYZ99", "Togg T10X", 80, 50, "kullanilabilir", 0.16, 5)
    yeni_seviye = arac.enerji_tuket(20)
    if yeni_seviye == 25.0 and arac.batarya_seviyesi == 25.0:
        print("BASARILI: kWh enerji dusumu dogru hesaplandi.")
    else:
        print("BASARISIZ: kWh enerji dusumu hatali.")


def test_durum_filtreleme(araclar):
    print("--- Duruma Gore Filtreleme Testi ---")
    servis = AracServisi(araclar)
    try:
        sonuc = servis.duruma_gore_araclari_listele("seferde")
        for arac in sonuc:
            if arac.arac_durumu == "seferde":
                print(f"BASARILI: {arac.plaka} durumuna gore bulundu.")
            else:
                print("BASARISIZ: Durum filtresi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_tur_filtreleme(araclar):
    print("--- Ture Gore Filtreleme Testi ---")
    servis = AracServisi(araclar)
    try:
        sonuc = servis.ture_gore_araclari_listele("Elektrikli Van")
        if len(sonuc) == 1 and isinstance(sonuc[0], ElektrikliVan):
            print("BASARILI: Arac turune gore filtrelendi.")
        else:
            print("BASARISIZ: Arac turu filtrelemesi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_dusuk_batarya(araclar):
    print("--- Dusuk Batarya Testi ---")
    servis = AracServisi(araclar)
    try:
        sonuc = servis.dusuk_bataryali_araclari_listele(70)
        for arac in sonuc:
            if arac.batarya_seviyesi <= 70:
                print(f"BASARILI: {arac.plaka} dusuk bataryali arac olarak bulundu.")
            else:
                print("BASARISIZ: Batarya filtresi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_menzil_siralama(araclar):
    print("--- Menzil Siralama Testi ---")
    servis = AracServisi(araclar)
    try:
        sonuc = servis.menzil_siralama()
        menziller = [arac.menzil_hesapla() for arac in sonuc]
        if menziller == sorted(menziller):
            print("BASARILI: Araclar menzile gore siralandi.")
        else:
            print("BASARISIZ: Menzil siralamasi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_batarya_raporu(araclar):
    print("--- Batarya Raporu Testi ---")
    servis = AracServisi(araclar)
    try:
        rapor = servis.batarya_durum_raporu()
        if len(rapor) == len(araclar):
            print("BASARILI: Batarya raporu olusturuldu.")
        else:
            print("BASARISIZ: Batarya raporu eksik.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_arac_sayisi(araclar):
    print("--- Arac Sayisi Testi ---")
    try:
        servis = AracServisi(araclar)
        sayi = servis.arac_sayisini_getir()
        if sayi == len(araclar):
            print(f"BASARILI: Toplam arac sayisi {sayi}.")
        else:
            print("BASARISIZ: Arac sayisi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_istatistikler(araclar):
    try:
        servis = AracServisi(araclar)
        toplam = servis.toplam_batarya_kapasitesi()
        enerji = servis.toplam_mevcut_enerji()
        ortalama = servis.ortalama_batarya_seviyesi()
        if toplam > 0 and enerji > 0 and ortalama > 0:
            print("BASARILI: Arac istatistikleri hesaplandi.")
        else:
            print("BASARISIZ: Istatistikler hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_arama_ve_filtreleme(araclar):
    try:
        servis = AracServisi(araclar)
        modeller = servis.modeli_ara("ford")
        plakalar = servis.plaka_baslangicina_gore_listele("19")
        if len(modeller) == 1 and len(plakalar) == 2:
            print("BASARILI: Model ve plaka aramasi dogru.")
        else:
            print("BASARISIZ: Arama sonucu hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_sarj_islemleri():
    print("--- Sarj Islemleri Testi ---")
    try:
        araclar = ornek_araclar()
        servis = AracServisi(araclar)
        servis.sarj_et("ARC-01", 5)
        servis.sarji_tamamla("ARC-02")
        if araclar[0].batarya_seviyesi == 95 and araclar[1].batarya_seviyesi == 100:
            print("BASARILI: Sarj islemleri dogru.")
        else:
            print("BASARISIZ: Sarj islemleri hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_durum_islemleri():
    print("--- Durum Islemleri Testi ---")
    try:
        araclar = ornek_araclar()
        servis = AracServisi(araclar)
        servis.bakima_al("ARC-01")
        servis.bakimdan_cikar("ARC-01")
        servis.sefere_baslat("ARC-01")
        if araclar[0].arac_durumu == "seferde":
            print("BASARILI: Durum islemleri dogru.")
        else:
            print("BASARISIZ: Durum islemleri hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_batarya_araligi(araclar):
    print("--- Batarya Araligi Testi ---")
    try:
        servis = AracServisi(araclar)
        bulunanlar = servis.batarya_araligina_gore_listele(60, 90)
        dogru = True
        for arac in bulunanlar:
            if not 60 <= arac.batarya_seviyesi <= 90:
                dogru = False
        if dogru and len(bulunanlar) > 0:
            print("BASARILI: Batarya araligindaki araclar bulundu.")
        else:
            print("BASARISIZ: Batarya araligi filtrelemesi hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_durum_ve_tur_filtreleme(araclar):
    print("--- Durum ve Tur Filtreleme Testi ---")
    try:
        servis = AracServisi(araclar)
        bulunanlar = servis.durum_ve_ture_gore_listele("kullanilabilir", "Elektrikli Araba")
        for arac in bulunanlar:
            if arac.arac_durumu != "kullanilabilir" or arac.arac_turu() != "Elektrikli Araba":
                print("BASARISIZ: Filtre hatali.")
                return
        print("BASARILI: Durum ve tur birlikte filtrelendi.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def test_filo_istatistikleri(araclar):
    print("--- Filo Istatistikleri Testi ---")
    try:
        servis = AracServisi(araclar)
        toplam_menzil = servis.toplam_tahmini_menzil()
        ortalama_kapasite = servis.ortalama_batarya_kapasitesi()
        en_yuksek = servis.en_yuksek_kapasiteli_arac()
        en_dusuk = servis.en_dusuk_kapasiteli_arac()
        if toplam_menzil > 0 and ortalama_kapasite > 0 and en_yuksek.batarya_kapasitesi >= en_dusuk.batarya_kapasitesi:
            print("BASARILI: Filo istatistikleri dogru hesaplandi.")
        else:
            print("BASARISIZ: Filo istatistikleri hatali.")
    except Exception as hata:
        print(f"BEKLENMEYEN HATA: {hata}")


def tum_testleri_calistir():
    araclar = ornek_araclar()
    test_arac_olusturma(araclar)
    test_gecersiz_arac_id(araclar)
    test_gecersiz_batarya(araclar)
    test_durum_degistirme(araclar)
    test_gecersiz_durum(araclar)
    test_arac_guncelleme(araclar)
    test_plaka_guncelleme(araclar)
    test_arac_turleri(araclar)
    test_menzil_hesaplama(araclar)
    test_batarya_hesaplamalari(araclar)
    test_enerji_tuket_metodu()
    test_durum_filtreleme(araclar)
    test_tur_filtreleme(araclar)
    test_dusuk_batarya(araclar)
    test_menzil_siralama(araclar)
    test_batarya_raporu(araclar)
    test_arac_sayisi(araclar)
    test_arac_silme(araclar)
    test_repository(araclar)
    test_lt_karsilastirma(araclar)
    test_istatistikler(araclar)
    test_arama_ve_filtreleme(araclar)
    test_sarj_islemleri()
    test_durum_islemleri()
    test_batarya_araligi(araclar)
    test_durum_ve_tur_filtreleme(araclar)
    test_filo_istatistikleri(araclar)


if __name__ == "__main__":
    tum_testleri_calistir()


