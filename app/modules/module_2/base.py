from abc import ABC, abstractmethod
from datetime import datetime


# Sarj oturumu siniflari icin soyut temel siniftir.
class SarjOturumuTemel(ABC):

    GECERLI_DURUMLAR = ("planlandi", "sarj_ediliyor", "tamamlandi", "iptal_edildi")

    def __init__(self, oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat):
        if not isinstance(oturum_id, str) or not oturum_id.strip():
            raise ValueError("Oturum ID boş olamaz.")

        if not isinstance(arac_id, str) or not arac_id.strip():
            raise ValueError("Araç ID boş olamaz.")

        self._oturum_id = oturum_id.strip()
        self._arac_id = arac_id.strip()
        self.istasyon_adi = istasyon_adi
        self.oturum_tarihi = oturum_tarihi
        self.batarya_seviyesi_dogrula(baslangic_seviyesi)
        self.batarya_seviyesi_dogrula(hedef_seviye)

        if hedef_seviye <= baslangic_seviyesi:
            raise ValueError("Hedef seviyesi başlangıç seviyesinden büyük olmalıdır.")

        self._baslangic_seviyesi = baslangic_seviyesi
        self._hedef_seviye = hedef_seviye
        self.batarya_kapasitesi = batarya_kapasitesi
        self.sarj_gucu = sarj_gucu
        self.birim_fiyat = birim_fiyat
        self._durum = "planlandi"

    @property
    def oturum_id(self):
        return self._oturum_id

    @property
    def arac_id(self):
        return self._arac_id

    @property
    def istasyon_adi(self):
        return self._istasyon_adi

    @istasyon_adi.setter
    def istasyon_adi(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("İstasyon adı boş olamaz.")
        self._istasyon_adi = deger.strip()

    @property
    def oturum_tarihi(self):
        return self._oturum_tarihi

    @oturum_tarihi.setter
    def oturum_tarihi(self, deger):
        if not isinstance(deger, datetime):
            raise ValueError("Oturum tarihi datetime türünde olmalıdır.")
        self._oturum_tarihi = deger

    @property
    def baslangic_seviyesi(self):
        return self._baslangic_seviyesi

    @baslangic_seviyesi.setter
    def baslangic_seviyesi(self, deger):
        self.batarya_seviyesi_dogrula(deger)
        if deger >= self.hedef_seviye:
            raise ValueError("Başlangıç seviyesi hedef seviyeden küçük olmalıdır.")
        self._baslangic_seviyesi = deger

    @property
    def hedef_seviye(self):
        return self._hedef_seviye

    @hedef_seviye.setter
    def hedef_seviye(self, deger):
        self.batarya_seviyesi_dogrula(deger)
        if deger <= self.baslangic_seviyesi:
            raise ValueError("Hedef seviyesi başlangıç seviyesinden büyük olmalıdır.")
        self._hedef_seviye = deger

    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi

    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self, deger):
        if not self.sayisal_mi(deger) or deger <= 0:
            raise ValueError("Batarya kapasitesi pozitif bir sayı olmalıdır.")
        self._batarya_kapasitesi = deger


    @property
    def sarj_gucu(self):
        return self._sarj_gucu

    @sarj_gucu.setter
    def sarj_gucu(self, deger):
        if not self.sayisal_mi(deger) or deger <= 0:
            raise ValueError("Şarj gücü pozitif bir sayı olmalıdır.")
        self._sarj_gucu = deger

    @property
    def birim_fiyat(self):
        return self._birim_fiyat

    @birim_fiyat.setter
    def birim_fiyat(self, deger):
        if not self.sayisal_mi(deger) or deger < 0:
            raise ValueError("Birim fiyat negatif olamaz.")
        self._birim_fiyat = deger

    @property
    def durum(self):
        return self._durum

    def oturumu_baslat(self):
        if self._durum != "planlandi":
            raise ValueError("Sadece planlanan oturum başlatılabilir.")
        self._durum = "sarj_ediliyor"

    def oturumu_tamamla(self):
        if self._durum != "sarj_ediliyor":
            raise ValueError("Sadece devam eden oturum tamamlanabilir.")
        self._durum = "tamamlandi"

    def oturumu_iptal_et(self):
        if self._durum not in ("planlandi", "sarj_ediliyor"):
            raise ValueError("Bu oturum iptal edilemez.")
        self._durum = "iptal_edildi"

    def oturum_durumunu_sifirla(self):
        if self._durum == "sarj_ediliyor":
            raise ValueError("Devam eden oturum sıfırlanamaz.")
        self._durum = "planlandi"

    def enerji_ihtiyaci_hesapla(self):
        return self.enerji_hesapla(self.batarya_kapasitesi, self.baslangic_seviyesi, self.hedef_seviye)

    def kalan_batarya_seviyesi(self):
        return 100 - self.baslangic_seviyesi

    def sarj_edilecek_yuzde(self):
        return self.hedef_seviye - self.baslangic_seviyesi

    def sarj_edilecek_enerji_bilgisi(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        return {
            "enerji": enerji,
            "birim": "kWh",
            "tahmini_maliyet": enerji * self.birim_fiyat
        }

    def oturum_ozeti_getir(self):
        return {
            "oturum_id": self.oturum_id,
            "arac_id": self.arac_id,
            "istasyon_adi": self.istasyon_adi,
            "oturum_tarihi": self.oturum_tarihi,
            "baslangic_seviyesi": self.baslangic_seviyesi,
            "hedef_seviye": self.hedef_seviye,
            "durum": self.durum
        }

    @abstractmethod
    def sure_hesapla(self):
        pass

    @abstractmethod
    def maliyet_hesapla(self):
        pass

    @classmethod
    def gecerli_durumlari_getir(cls):
        return cls.GECERLI_DURUMLAR

    @classmethod
    def durum_gecerli_mi(cls, durum):
        return isinstance(durum, str) and durum in cls.GECERLI_DURUMLAR

    @classmethod
    def durum_aciklamasi_getir(cls, durum):
        aciklamalar = {
            "planlandi": "Şarj oturumu planlandı.",
            "sarj_ediliyor": "Araç şarj ediliyor.",
            "tamamlandi": "Şarj işlemi tamamlandı.",
            "iptal_edildi": "Şarj oturumu iptal edildi."
        }
        if not cls.durum_gecerli_mi(durum):
            raise ValueError("Geçersiz oturum durumu.")
        return aciklamalar[durum]

    @staticmethod
    def sayisal_mi(deger):
        return isinstance(deger, (int, float)) and not isinstance(deger, bool)

    @staticmethod
    def batarya_seviyesi_dogrula(seviye):
        if not SarjOturumuTemel.sayisal_mi(seviye):
            raise ValueError("Batarya seviyesi sayısal olmalıdır.")
        if not 0 <= seviye <= 100:
            raise ValueError("Batarya seviyesi 0 ile 100 arasında olmalıdır.")
        return True

    @staticmethod
    def enerji_hesapla(batarya_kapasitesi, baslangic_seviyesi, hedef_seviye):
        if not SarjOturumuTemel.sayisal_mi(batarya_kapasitesi) or batarya_kapasitesi <= 0:
            raise ValueError("Batarya kapasitesi pozitif bir sayı olmalıdır.")
        SarjOturumuTemel.batarya_seviyesi_dogrula(baslangic_seviyesi)
        SarjOturumuTemel.batarya_seviyesi_dogrula(hedef_seviye)
        if hedef_seviye <= baslangic_seviyesi:
            raise ValueError("Hedef seviyesi başlangıç seviyesinden büyük olmalıdır.")
        return batarya_kapasitesi * (hedef_seviye - baslangic_seviyesi) / 100

    @staticmethod
    def maliyet_hesapla_genel(enerji, birim_fiyat):
        if not SarjOturumuTemel.sayisal_mi(enerji) or enerji < 0:
            raise ValueError("Enerji negatif olamaz.")
        if not SarjOturumuTemel.sayisal_mi(birim_fiyat) or birim_fiyat < 0:
            raise ValueError("Birim fiyat negatif olamaz.")
        return enerji * birim_fiyat
