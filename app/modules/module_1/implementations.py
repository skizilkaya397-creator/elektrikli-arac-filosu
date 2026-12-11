from .base import AracTemel


# Koltuk sayisi ozelligine sahip elektrikli otomobil sinifidir.
class ElektrikliAraba(AracTemel):
    # Elektrikli araba ozelliklerini baslatir.
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim, koltuk_sayisi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim)
        self.koltuk_sayisi = koltuk_sayisi

    @property
    def koltuk_sayisi(self):
        return self._koltuk_sayisi

    @koltuk_sayisi.setter
    def koltuk_sayisi(self, yeni_sayi):
        if isinstance(yeni_sayi, bool) or not isinstance(yeni_sayi, int):
            raise TypeError("Koltuk sayısı tam sayı olmalıdır.")
        if yeni_sayi <= 0:
            raise ValueError("Koltuk sayısı sıfırdan büyük olmalıdır.")
        self._koltuk_sayisi = yeni_sayi

    def arac_bilgisi(self):
        return (
            f"Araç ID: {self.arac_id}, Plaka: {self.plaka}, "
            f"Model: {self.model}, Batarya: {self.batarya_kapasitesi} kWh, "
            f"Batarya Seviyesi: %{self.batarya_seviyesi}, "
            f"Durum: {self.arac_durumu}, "
            f"Koltuk Sayısı: {self.koltuk_sayisi}"
        )

    def arac_turu(self):
        return "Elektrikli Araba"

    def menzil_hesapla(self):
        return self.mevcut_enerji() / self.km_basina_tuketim


class ElektrikliVan(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim, yuk_kapasitesi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim)
        self.yuk_kapasitesi = yuk_kapasitesi

    @property
    def yuk_kapasitesi(self):
        return self._yuk_kapasitesi

    @yuk_kapasitesi.setter
    def yuk_kapasitesi(self, yeni_kapasite):
        if isinstance(yeni_kapasite, bool) or not isinstance(yeni_kapasite, (int, float)):
            raise TypeError("Yük kapasitesi sayısal olmalıdır.")
        if yeni_kapasite <= 0:
            raise ValueError("Yük kapasitesi sıfırdan büyük olmalıdır.")
        self._yuk_kapasitesi = yeni_kapasite

    def arac_bilgisi(self):
        return (
            f"Araç ID: {self.arac_id}, Plaka: {self.plaka}, "
            f"Model: {self.model}, Batarya: {self.batarya_kapasitesi} kWh, "
            f"Batarya Seviyesi: %{self.batarya_seviyesi}, "
            f"Durum: {self.arac_durumu}, "
            f"Yük Kapasitesi: {self.yuk_kapasitesi} kg"
        )

    def arac_turu(self):
        return "Elektrikli Van"

    def menzil_hesapla(self):
        return self.mevcut_enerji() / self.km_basina_tuketim


# Yolcu kapasitesi ozelligine sahip elektrikli minibus sinifidir.
class ElektrikliMinibus(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim, yolcu_kapasitesi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim)
        self.yolcu_kapasitesi = yolcu_kapasitesi

    @property
    def yolcu_kapasitesi(self):
        return self._yolcu_kapasitesi

    @yolcu_kapasitesi.setter
    def yolcu_kapasitesi(self, yeni_kapasite):
        if isinstance(yeni_kapasite, bool) or not isinstance(yeni_kapasite, int):
            raise TypeError("Yolcu kapasitesi tam sayı olmalıdır.")
        if yeni_kapasite <= 0:
            raise ValueError("Yolcu kapasitesi sıfırdan büyük olmalıdır.")
        self._yolcu_kapasitesi = yeni_kapasite

    def arac_bilgisi(self):
        return (
            f"Araç ID: {self.arac_id}, Plaka: {self.plaka}, "
            f"Model: {self.model}, Batarya: {self.batarya_kapasitesi} kWh, "
            f"Batarya Seviyesi: %{self.batarya_seviyesi}, "
            f"Durum: {self.arac_durumu}, "
            f"Yolcu Kapasitesi: {self.yolcu_kapasitesi}"
        )

    def arac_turu(self):
        return "Elektrikli Minibüs"

    def menzil_hesapla(self):
        return self.mevcut_enerji() / self.km_basina_tuketim


# Filodaki araclarin is kurallarini ve durum gecislerini yoneten servis sinifidir.
class AracServisi:
    def __init__(self, araclar=None):
        if araclar is None:
            araclar = []
        self.araclar = araclar

    def arac_ekle(self, arac):
        if not isinstance(arac, AracTemel):
            raise TypeError("Yalnızca geçerli araç nesneleri eklenebilir.")
        if self.plakaya_gore_arac_bul(arac.plaka) is not None:
            raise ValueError("Bu plakaya sahip bir araç zaten kayıtlı.")
        if self.arac_idye_gore_bul(arac.arac_id) is not None:
            raise ValueError("Bu ID değerine sahip bir araç zaten kayıtlı.")
        self.araclar.append(arac)
        return arac

    def arac_sil(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            raise ValueError("Silinecek araç bulunamadı.")
        self.araclar.remove(arac)
        return arac

    def arac_guncelle(self, arac_id, **yeni_bilgiler):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            raise ValueError("Güncellenecek araç bulunamadı.")
        izin_verilen_alanlar = ("plaka", "model", "batarya_kapasitesi", "batarya_seviyesi", "arac_durumu", "km_basina_tuketim")
        for alan, deger in yeni_bilgiler.items():
            if alan not in izin_verilen_alanlar:
                raise ValueError(f"Güncellenemeyen alan: {alan}")

            if alan == "plaka":
                bulunan = self.plakaya_gore_arac_bul(deger)
                if bulunan is not None and bulunan != arac:
                    raise ValueError("Bu plaka başka bir araçta kayıtlı.")
                arac.plaka = deger

            elif alan == "model":
                arac.model = deger

            elif alan == "batarya_kapasitesi":
                arac.batarya_kapasitesi = deger

            elif alan == "batarya_seviyesi":
                arac.batarya_seviyesi = deger

            elif alan == "arac_durumu":
                arac.arac_durumu = deger

            elif alan == "km_basina_tuketim":
                arac.km_basina_tuketim = deger

        return arac

    def durum_degistir(self, arac_id, yeni_durum):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            raise ValueError("Araç bulunamadı.")
        arac.arac_durumu = yeni_durum
        return arac

    def plakaya_gore_arac_bul(self, plaka):
        for arac in self.araclar:
            if arac.plaka == plaka:
                return arac
        return None

    def arac_idye_gore_bul(self, arac_id):
        for arac in self.araclar:
            if arac.arac_id == arac_id:
                return arac
        return None

    def duruma_gore_araclari_listele(self, durum):
        if not AracTemel.durum_gecerli_mi(durum):
            raise ValueError("Geçersiz araç durumu.")
        return [arac for arac in self.araclar if arac.arac_durumu == durum]

    def ture_gore_araclari_listele(self, tur):
        return [arac for arac in self.araclar if arac.arac_turu() == tur]

    def dusuk_bataryali_araclari_listele(self, sinir=20):
        if isinstance(sinir, bool) or not isinstance(sinir, (int, float)):
            raise TypeError("Batarya sınırı sayısal olmalıdır.")
        if not 0 <= sinir <= 100:
            raise ValueError("Batarya sınırı 0 ile 100 arasında olmalıdır.")
        return [arac for arac in self.araclar if arac.batarya_seviyesi <= sinir]

    def tum_araclari_listele(self):
        return self.araclar.copy()

    def arac_sayisini_getir(self):
        return len(self.araclar)

    def menzil_siralama(self):
        sirali = self.araclar.copy()
        for i in range(len(sirali)):
            for j in range(0, len(sirali) - i - 1):
                if sirali[j + 1] < sirali[j]:
                    sirali[j], sirali[j + 1] = sirali[j + 1], sirali[j]
        return sirali

    def batarya_durum_raporu(self):
        rapor = []
        for arac in self.araclar:
            rapor.append({
                "arac_id": arac.arac_id,
                "plaka": arac.plaka,
                "mevcut_enerji": arac.mevcut_enerji(),
                "batarya_seviyesi": arac.batarya_seviyesi,
                "tahmini_menzil": arac.menzil_hesapla()
            })
        return rapor

    def araclari_duruma_gore_say(self, durum):
        sayi = 0
        for arac in self.araclar:
            if arac.arac_durumu == durum:
                sayi += 1
        return sayi

    def araclari_ture_gore_say(self, tur):
        sayi = 0
        for arac in self.araclar:
            if arac.arac_turu() == tur:
                sayi += 1
        return sayi

    def toplam_batarya_kapasitesi(self):
        toplam = 0
        for arac in self.araclar:
            toplam += arac.batarya_kapasitesi
        return toplam

    def toplam_mevcut_enerji(self):
        toplam = 0
        for arac in self.araclar:
            toplam += arac.mevcut_enerji()
        return toplam

    def ortalama_batarya_seviyesi(self):
        if len(self.araclar) == 0:
            return 0
        toplam = 0
        for arac in self.araclar:
            toplam += arac.batarya_seviyesi
        return toplam / len(self.araclar)

    def ortalama_menzil(self):
        if len(self.araclar) == 0:
            return 0
        toplam = 0
        for arac in self.araclar:
            toplam += arac.menzil_hesapla()
        return toplam / len(self.araclar)

    def modeli_ara(self, aranan_model):
        bulunanlar = []
        aranan_model = aranan_model.lower()
        for arac in self.araclar:
            if aranan_model in arac.model.lower():
                bulunanlar.append(arac)
        return bulunanlar

    def plaka_baslangicina_gore_listele(self, baslangic):
        bulunanlar = []
        for arac in self.araclar:
            if arac.plaka.startswith(baslangic):
                bulunanlar.append(arac)
        return bulunanlar

    def menzili_asagida_araclari_listele(self, sinir):
        bulunanlar = []
        for arac in self.araclar:
            if arac.menzil_hesapla() < sinir:
                bulunanlar.append(arac)
        return bulunanlar

    def menzili_yuksek_araclari_listele(self, sinir):
        bulunanlar = []
        for arac in self.araclar:
            if arac.menzil_hesapla() >= sinir:
                bulunanlar.append(arac)
        return bulunanlar

    def sarj_et(self, arac_id, eklenecek_seviye):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        if isinstance(eklenecek_seviye, bool) or not isinstance(eklenecek_seviye, (int, float)) or eklenecek_seviye <= 0:
            return False
        yeni_seviye = arac.batarya_seviyesi + eklenecek_seviye
        if yeni_seviye > 100:
            yeni_seviye = 100
        if yeni_seviye < 0:
            yeni_seviye = 0
        arac.batarya_seviyesi = yeni_seviye
        arac.arac_durumu = "sarjda"
        return arac

    def sarji_tamamla(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        arac.batarya_seviyesi = 100
        arac.arac_durumu = "kullanilabilir"
        return arac

    def sefere_baslat(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        if arac.arac_durumu != "kullanilabilir":
            return False
        if arac.batarya_seviyesi <= 0:
            return False
        arac.arac_durumu = "seferde"
        return arac

    def seferi_bitir(self, arac_id, mesafe, tuketilen_kwh=None):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        if tuketilen_kwh is not None:
            arac.enerji_tuket(tuketilen_kwh)
        else:
            arac.batarya_seviyesi = arac.kalan_batarya_seviyesi(mesafe)
        arac.arac_durumu = "kullanilabilir"
        return arac

    def bakima_al(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        arac.arac_durumu = "bakimda"
        return arac

    def bakimdan_cikar(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return False
        arac.arac_durumu = "kullanilabilir"
        return arac

    def kullanima_hazir_araclari_listele(self):
        bulunanlar = []
        for arac in self.araclar:
            if arac.arac_kullanima_hazir_mi():
                bulunanlar.append(arac)
        return bulunanlar

    def sarj_gereken_araclari_listele(self, sinir=20):
        bulunanlar = []
        for arac in self.araclar:
            if arac.batarya_dolumu_gerekli_mi(sinir):
                bulunanlar.append(arac)
        return bulunanlar

    def durum_ozeti(self):
        ozet = {}
        for durum in AracTemel.durumlar_listesi():
            ozet[durum] = self.araclari_duruma_gore_say(durum)
        return ozet

    def tur_ozeti(self):
        turler = ["Elektrikli Araba", "Elektrikli Van", "Elektrikli Minibüs"]
        ozet = {}
        for tur in turler:
            ozet[tur] = self.araclari_ture_gore_say(tur)
        return ozet

    def arac_ozet_bilgisi(self, arac_id):
        arac = self.arac_idye_gore_bul(arac_id)
        if arac is None:
            return None
        bilgi = arac.arac_batarya_bilgisi()
        bilgi["arac_turu"] = arac.arac_turu()
        bilgi["menzil"] = arac.menzil_hesapla()
        bilgi["durum"] = arac.arac_durumu
        return bilgi

    def tum_arac_bilgilerini_getir(self):
        bilgiler = []
        for arac in self.araclar:
            bilgiler.append(arac.arac_bilgisi())
        return bilgiler

    def en_yuksek_bataryali_arac(self):
        if len(self.araclar) == 0:
            return None
        en_yuksek = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.batarya_seviyesi > en_yuksek.batarya_seviyesi:
                en_yuksek = arac
        return en_yuksek

    def en_dusuk_bataryali_arac(self):
        if len(self.araclar) == 0:
            return None
        en_dusuk = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.batarya_seviyesi < en_dusuk.batarya_seviyesi:
                en_dusuk = arac
        return en_dusuk

    def en_uzun_menzilli_arac(self):
        if len(self.araclar) == 0:
            return None
        en_uzun = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.menzil_hesapla() > en_uzun.menzil_hesapla():
                en_uzun = arac
        return en_uzun

    def en_kisa_menzilli_arac(self):
        if len(self.araclar) == 0:
            return None
        en_kisa = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.menzil_hesapla() < en_kisa.menzil_hesapla():
                en_kisa = arac
        return en_kisa

    def batarya_araligina_gore_listele(self, alt_sinir, ust_sinir):
        bulunanlar = []
        for arac in self.araclar:
            if alt_sinir <= arac.batarya_seviyesi <= ust_sinir:
                bulunanlar.append(arac)
        return bulunanlar

    def durum_ve_ture_gore_listele(self, durum, tur):
        bulunanlar = []
        for arac in self.araclar:
            if arac.arac_durumu == durum and arac.arac_turu() == tur:
                bulunanlar.append(arac)
        return bulunanlar

    def toplam_tahmini_menzil(self):
        toplam = 0
        for arac in self.araclar:
            toplam += arac.menzil_hesapla()
        return toplam

    def ortalama_batarya_kapasitesi(self):
        if len(self.araclar) == 0:
            return 0
        toplam = 0
        for arac in self.araclar:
            toplam += arac.batarya_kapasitesi
        return toplam / len(self.araclar)

    def en_yuksek_kapasiteli_arac(self):
        if len(self.araclar) == 0:
            return None
        en_yuksek = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.batarya_kapasitesi > en_yuksek.batarya_kapasitesi:
                en_yuksek = arac
        return en_yuksek

    def en_dusuk_kapasiteli_arac(self):
        if len(self.araclar) == 0:
            return None
        en_dusuk = self.araclar[0]
        for arac in self.araclar[1:]:
            if arac.batarya_kapasitesi < en_dusuk.batarya_kapasitesi:
                en_dusuk = arac
        return en_dusuk


