from abc import ABC, abstractmethod
from datetime import datetime

class SarjOturumuTemel(ABC):

    GECERLI_DURUMLAR = ("planlandi", "sarj_ediliyor", "tamamlandi", "iptal_edildi")

    def __init__(self, oturum_id, arac_id,
                istasyon_adi, oturum_tarihi,
                baslangic_seviyesi, hedef_seviye,
                batarya_kapasitesi, sarj_gucu, birim_fiyat):

        if not isinstance(oturum_id, str) or not oturum_id.strip():
            raise ValueError("Oturum kimliği boş olamaz")
        self._oturum_id = oturum_id.strip()
                     
        if not isinstance(arac_id, str) or not arac_id.strip():
            raise ValueError("Araç kimliği boş olamaz")
            
        self._arac_id = arac_id.strip()
        self.istasyon_adi = istasyon_adi
        self.oturum_tarihi = oturum_tarihi
        self.batarya_seviyesi_dogrula(baslangic_seviyesi)
        self.batarya_seviyesi_dogrula(hedef_seviye)
        self.batarya_kapasitesi = batarya_kapasitesi
        self.sarj_gucu = sarj_gucu
        self.birim_fiyat = birim_fiyat
                     
        if hedef_seviye <= baslangic_seviyesi:
            raise ValueError("Hedef değer başlangıç değerinden büyük olmalıdır")
            
        self._baslangic_seviyesi = baslangic_seviyesi
        self._hedef_seviye = hedef_seviye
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
            raise ValueError("İstasyon adı boş olamaz ve metin olmalıdır")
        self._istasyon_adi = deger.strip()

    @property
    def oturum_tarihi(self):
        return self._oturum_tarihi

    @oturum_tarihi.setter
    def oturum_tarihi(self, deger):
        if not isinstance(deger, datetime):
            raise ValueError("Geçersiz tarih")
        self._oturum_tarihi = deger

    @property
    def baslangic_seviyesi(self):
        return self._baslangic_seviyesi

    @baslangic_seviyesi.setter
    def baslangic_seviyesi(self, deger):
        if isinstance(deger, bool) or not isinstance(deger, (int, float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0 <= deger <= 100:
            raise ValueError("Başlangıç seviyesi 0 ile 100 arasında olmalıdır")
        if deger >= self.hedef_seviye:
            raise ValueError("Başlangıç değeri hedeften küçük olmalıdır")
        self._baslangic_seviyesi = deger

    @property
    def hedef_seviye(self):
        return self._hedef_seviye

    @hedef_seviye.setter
    def hedef_seviye(self, deger):
        if isinstance(deger, bool) or not isinstance(deger, (int, float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0 <= deger <= 100:
            raise ValueError("Hedef seviyesi 0 ile 100 arasında olmalıdır")
        if self.baslangic_seviyesi >= deger:
            raise ValueError("Hedef değer başlangıç değerinden büyük olmalıdır")
        self._hedef_seviye = deger

    @property
    def durum(self):
        return self._durum
    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi

    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Batarya kapasitesi sayısal olmalı")
        if deger<=0:
            raise ValueError("Batarya kapasitesi 0'dan büyük olmalı")
        self._batarya_kapasitesi=deger

    @property
    def sarj_gucu(self):
        return self._sarj_gucu

    @sarj_gucu.setter
    def sarj_gucu(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Şarjın gücü sayısal olmalı")
        if deger<=0:
            raise ValueError("Şarjın gücü 0'dan büyük olmalı")
        self._sarj_gucu=deger

    @property
    def birim_fiyat(self):
        return self._birim_fiyat

    @birim_fiyat.setter
    def birim_fiyat(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Birim fiyatı sayısal olmalı")
        if deger<0:
            raise ValueError("Birim fiyatı negatif olamaz")
        self._birim_fiyat=deger

    def oturumu_baslat(self):
        if self._durum != "planlandi":
            raise ValueError("Yalnızca planlanan oturum başlatılabilir")

        self._durum = "sarj_ediliyor"

    def oturumu_tamamla(self):
        if self._durum != "sarj_ediliyor":
            raise ValueError("Yalnızca şarj edilen oturum tamamlanabilir")
        self._durum = "tamamlandi"

    def oturumu_iptal_et(self):
        if self._durum not in ("planlandi", "sarj_ediliyor"):
            raise ValueError("Bu oturum iptal edilemez")
        self._durum = "iptal_edildi"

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
        if not isinstance(durum,str):
            return False
        return durum in cls.GECERLI_DURUMLAR

    @staticmethod
    def batarya_seviyesi_dogrula(seviye):
        if isinstance(seviye, bool) or not isinstance(seviye, (int, float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0 <= seviye <= 100:
            raise ValueError("Batarya seviyesi 0 ile 100 arasında olmalıdır")
        return True

    @staticmethod
    def enerji_hesapla(batarya_kapasitesi, baslangic_seviyesi, hedef_seviye):
        if isinstance(batarya_kapasitesi, bool) or not isinstance(batarya_kapasitesi, (int, float)):
            raise ValueError("Batarya kapasitesi sayısal olmalıdır")
        if batarya_kapasitesi <= 0:
            raise ValueError("Batarya kapasitesi 0'dan büyük olmalıdır")
            
        SarjOturumuTemel.batarya_seviyesi_dogrula(baslangic_seviyesi)
        SarjOturumuTemel.batarya_seviyesi_dogrula(hedef_seviye)
        
        if hedef_seviye <= baslangic_seviyesi:
            raise ValueError("Hedef seviye başlangıç seviyesinden büyük olmalıdır")
        return batarya_kapasitesi * (hedef_seviye - baslangic_seviyesi) / 100

