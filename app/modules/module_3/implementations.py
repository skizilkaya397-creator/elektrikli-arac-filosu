from .base import SeferHatasi, SeferTemeli


class TeslimatSeferi(SeferTemeli):
    def __init__(
        self,
        sefer_id,
        arac_id,
        surucu_adi,
        mesafe_km,
        sefer_tarihi,
        paket_agirligi_kg,
        durak_sayisi=1,
        durum="planlandi",
    ):
        super().__init__(sefer_id, arac_id, surucu_adi, mesafe_km, sefer_tarihi, durum)
        self.paket_agirligi_kg = paket_agirligi_kg
        self.durak_sayisi = durak_sayisi

    @property
    def paket_agirligi_kg(self):
        return self._paket_agirligi_kg

    @paket_agirligi_kg.setter
    def paket_agirligi_kg(self, deger):
        if isinstance(deger, bool):
            raise SeferHatasi("paket_agirligi_kg mantiksal deger olamaz.")
        if not isinstance(deger, (int, float)):
            raise SeferHatasi("paket_agirligi_kg sayisal olmalidir.")
        if deger <= 0:
            raise SeferHatasi("paket_agirligi_kg sifirdan buyuk olmalidir.")
        self._paket_agirligi_kg = deger

    @property
    def durak_sayisi(self):
        return self._durak_sayisi

    @durak_sayisi.setter
    def durak_sayisi(self, deger):
        if isinstance(deger, bool):
            raise SeferHatasi("durak_sayisi mantiksal deger olamaz.")
        if not isinstance(deger, int):
            raise SeferHatasi("durak_sayisi tam sayi olmalidir.")
        if deger < 1:
            raise SeferHatasi("durak_sayisi en az 1 olmalidir.")
        self._durak_sayisi = deger

    def batarya_tuketimi_hesapla(self):
        temel_tuketim = self.mesafe_km * 0.22
        agirlik_ek = self.paket_agirligi_kg * 0.015
        durak_ek = self.durak_sayisi * 0.35
        toplam_tuketim = temel_tuketim + agirlik_ek + durak_ek
        return round(toplam_tuketim, 2)

    def tahmini_sure_dakika(self):
        surus_dakika = (self.mesafe_km / 45.0) * 60.0
        durak_dakika = self.durak_sayisi * 8.0
        toplam_sure = surus_dakika + durak_dakika
        return round(toplam_sure, 1)

    def durak_ekle(self, adet=1):
        if isinstance(adet, bool) or not isinstance(adet, int) or adet <= 0:
            raise SeferHatasi("eklenecek durak sayisi pozitif tam sayi olmalidir.")
        yeni_sayi = self.durak_sayisi + adet
        self.durak_sayisi = yeni_sayi
        return self.durak_sayisi


class YolcuSeferi(SeferTemeli):
    def __init__(
        self,
        sefer_id,
        arac_id,
        surucu_adi,
        mesafe_km,
        sefer_tarihi,
        yolcu_sayisi,
        klima_acik=False,
        durum="planlandi",
    ):
        super().__init__(sefer_id, arac_id, surucu_adi, mesafe_km, sefer_tarihi, durum)
        self.yolcu_sayisi = yolcu_sayisi
        self.klima_acik = klima_acik

    @property
    def yolcu_sayisi(self):
        return self._yolcu_sayisi

    @yolcu_sayisi.setter
    def yolcu_sayisi(self, deger):
        if isinstance(deger, bool):
            raise SeferHatasi("yolcu_sayisi mantiksal deger olamaz.")
        if not isinstance(deger, int):
            raise SeferHatasi("yolcu_sayisi tam sayi olmalidir.")
        if deger <= 0:
            raise SeferHatasi("yolcu_sayisi sifirdan buyuk olmalidir.")
        self._yolcu_sayisi = deger

    @property
    def klima_acik(self):
        return self._klima_acik

    @klima_acik.setter
    def klima_acik(self, deger):
        if not isinstance(deger, bool):
            raise SeferHatasi("klima_acik True veya False olmalidir.")
        self._klima_acik = deger

    def batarya_tuketimi_hesapla(self):
        temel_tuketim = self.mesafe_km * 0.20
        yolcu_ek = self.yolcu_sayisi * 0.08
        klima_ek = 0.0
        if self.klima_acik:
            klima_ek = self.mesafe_km * 0.04
        toplam_tuketim = temel_tuketim + yolcu_ek + klima_ek
        return round(toplam_tuketim, 2)

    def tahmini_sure_dakika(self):
        surus_dakika = (self.mesafe_km / 50.0) * 60.0
        binis_inis_dakika = self.yolcu_sayisi * 1.5
        toplam_sure = surus_dakika + binis_inis_dakika
        return round(toplam_sure, 1)

    def yolcu_ekle(self, ek_yolcu=1):
        if isinstance(ek_yolcu, bool) or not isinstance(ek_yolcu, int) or ek_yolcu <= 0:
            raise SeferHatasi("ek_yolcu pozitif tam sayi olmalidir.")
        yeni_yolcu = self.yolcu_sayisi + ek_yolcu
        self.yolcu_sayisi = yeni_yolcu
        return self.yolcu_sayisi


class HizmetSeferi(SeferTemeli):
    def __init__(
        self,
        sefer_id,
        arac_id,
        surucu_adi,
        mesafe_km,
        sefer_tarihi,
        hizmet_turu="bakim",
        saha_suresi_dakika=30,
        durum="planlandi",
    ):
        super().__init__(sefer_id, arac_id, surucu_adi, mesafe_km, sefer_tarihi, durum)
        self.hizmet_turu = hizmet_turu
        self.saha_suresi_dakika = saha_suresi_dakika

    @property
    def hizmet_turu(self):
        return self._hizmet_turu

    @hizmet_turu.setter
    def hizmet_turu(self, deger):
        if not isinstance(deger, str):
            raise SeferHatasi("hizmet_turu metin olmalidir.")
        temiz_tur = deger.strip()
        if temiz_tur == "":
            raise SeferHatasi("hizmet_turu bos olamaz.")
        self._hizmet_turu = temiz_tur

    @property
    def saha_suresi_dakika(self):
        return self._saha_suresi_dakika

    @saha_suresi_dakika.setter
    def saha_suresi_dakika(self, deger):
        if isinstance(deger, bool):
            raise SeferHatasi("saha_suresi_dakika mantiksal deger olamaz.")
        if not isinstance(deger, (int, float)):
            raise SeferHatasi("saha_suresi_dakika sayisal olmalidir.")
        if deger <= 0:
            raise SeferHatasi("saha_suresi_dakika sifirdan buyuk olmalidir.")
        self._saha_suresi_dakika = deger

    def batarya_tuketimi_hesapla(self):
        temel_tuketim = self.mesafe_km * 0.19
        saha_ek = (self.saha_suresi_dakika / 60.0) * 1.2
        toplam_tuketim = temel_tuketim + saha_ek
        return round(toplam_tuketim, 2)

    def tahmini_sure_dakika(self):
        surus_dakika = (self.mesafe_km / 40.0) * 60.0
        toplam_sure = surus_dakika + self.saha_suresi_dakika
        return round(toplam_sure, 1)

    def saha_suresi_artir(self, ek_dakika):
        if isinstance(ek_dakika, bool) or not isinstance(ek_dakika, (int, float)) or ek_dakika <= 0:
            raise SeferHatasi("ek_dakika sifirdan buyuk sayi olmalidir.")
        yeni_sure = self.saha_suresi_dakika + ek_dakika
        self.saha_suresi_dakika = yeni_sure
        return self.saha_suresi_dakika
class SeferServisi:
    def __init__(self, depo):
        if depo is None or not hasattr(depo, "ekle") or not hasattr(depo, "tumunu_getir"):
            raise SeferHatasi("Gecerli bir SeferDeposu nesnesi verilmelidir.")
        self._depo = depo

    @property
    def depo(self):
        return self._depo

    def sefer_olustur(self, sefer):
        if not isinstance(sefer, SeferTemeli):
            raise SeferHatasi("Sadece SeferTemeli turevi sefer olusturulabilir.")
        eklenen = self._depo.ekle(sefer)
        return eklenen

    def seferi_getir_veya_hata(self, sefer_id):
        sefer = self._depo.id_ile_bul(sefer_id)
        if sefer is None:
            raise SeferHatasi("Sefer bulunamadi: " + str(sefer_id))
        return sefer

    def seferi_baslat(self, sefer_id):
        sefer = self.seferi_getir_veya_hata(sefer_id)
        if sefer.durum != "planlandi":
            raise SeferHatasi("Sadece 'planlandi' durumundaki sefer baslatilabilir.")
        sefer.durum = "aktif"
        return sefer

    def seferi_tamamla(self, sefer_id):
        sefer = self.seferi_getir_veya_hata(sefer_id)
        if sefer.durum != "aktif":
            raise SeferHatasi("Sadece 'aktif' durumundaki sefer tamamlanabilir.")
        sefer.durum = "tamamlandi"
        return sefer

    def seferi_iptal_et(self, sefer_id):
        sefer = self.seferi_getir_veya_hata(sefer_id)
        sefer.durum = "iptal_edildi"
        return sefer

    def surucu_degistir(self, sefer_id, yeni_surucu_adi):
        sefer = self.seferi_getir_veya_hata(sefer_id)
        sefer.surucu_adi = yeni_surucu_adi
        return sefer

    def mesafe_guncelle(self, sefer_id, yeni_mesafe_km):
        sefer = self.seferi_getir_veya_hata(sefer_id)
        sefer.mesafe_km = yeni_mesafe_km
        return sefer

    def liste_toplam_batarya(self, sefer_listesi):
        toplam = 0.0
        for sefer in sefer_listesi:
            toplam = toplam + sefer.batarya_tuketimi_hesapla()
        return round(toplam, 2)

    def liste_toplam_sure(self, sefer_listesi):
        toplam = 0.0
        for sefer in sefer_listesi:
            toplam = toplam + sefer.tahmini_sure_dakika()
        return round(toplam, 1)

    def toplam_batarya_tuketimi(self):
        return self.liste_toplam_batarya(self._depo.tumunu_getir())

    def toplam_tahmini_sure(self):
        return self.liste_toplam_sure(self._depo.tumunu_getir())

    def arac_performans_ozeti(self, arac_id):
        seferler = self._depo.araca_gore_getir(arac_id)
        return {
            "arac_id": arac_id,
            "sefer_sayisi": len(seferler),
            "toplam_batarya_kwh": self.liste_toplam_batarya(seferler),
            "toplam_sure_dakika": self.liste_toplam_sure(seferler),
        }

    def surucu_performans_ozeti(self, surucu_adi):
        seferler = self._depo.surucuye_gore_getir(surucu_adi)
        return {
            "surucu_adi": surucu_adi,
            "sefer_sayisi": len(seferler),
            "toplam_batarya_kwh": self.liste_toplam_batarya(seferler),
            "toplam_sure_dakika": self.liste_toplam_sure(seferler),
        }

    def ture_gore_grupla(self):
        gruplar = {
            "teslimat": [],
            "yolcu": [],
            "hizmet": [],
        }
        for sefer in self._depo.tumunu_getir():
            if isinstance(sefer, TeslimatSeferi):
                gruplar["teslimat"].append(sefer)
            elif isinstance(sefer, YolcuSeferi):
                gruplar["yolcu"].append(sefer)
            elif isinstance(sefer, HizmetSeferi):
                gruplar["hizmet"].append(sefer)
        return gruplar