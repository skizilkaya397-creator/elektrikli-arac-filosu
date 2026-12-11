from abc import ABC, abstractmethod


# Elektrikli arac siniflari icin soyut temel siniftir.
class AracTemel(ABC):
    olusturulan_arac_sayisi = 0


    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu, km_basina_tuketim):
        self.arac_id = arac_id
        self.plaka = plaka
        self.model = model
        self.batarya_kapasitesi = batarya_kapasitesi
        self.batarya_seviyesi = batarya_seviyesi
        self.arac_durumu = arac_durumu
        self.km_basina_tuketim = km_basina_tuketim
        AracTemel.arac_sayisini_artir()

    
    @classmethod
    def arac_sayisini_artir(cls):
        cls.olusturulan_arac_sayisi += 1

    
    @classmethod
    def arac_sayisini_getir(cls):
        return cls.olusturulan_arac_sayisi

    
    @staticmethod
    def durumlar_listesi():
        return ("kullanilabilir", "seferde", "sarjda", "bakimda")

    
    @staticmethod
    def durum_gecerli_mi(durum):
        return durum in AracTemel.durumlar_listesi()

    
    @property
    def arac_id(self):
        return self._arac_id

    
    @arac_id.setter
    def arac_id(self, yeni_id):
        if not isinstance(yeni_id, str):
            raise TypeError("Araç ID metin türünde olmalıdır.")
        yeni_id = yeni_id.strip()
        if not yeni_id:
            raise ValueError("Araç ID boş bırakılamaz.")
        self._arac_id = yeni_id

    
    @property
    def plaka(self):
        return self._plaka


    @plaka.setter
    def plaka(self, yeni_plaka):
        if not isinstance(yeni_plaka, str):
            raise TypeError("Plaka metin türünde olmalıdır.")
        yeni_plaka = yeni_plaka.strip()
        if not yeni_plaka:
            raise ValueError("Plaka boş bırakılamaz.")
        self._plaka = yeni_plaka


    @property
    def model(self):
        return self._model


    @model.setter
    def model(self, yeni_model):
        if not isinstance(yeni_model, str):
            raise TypeError("Model metin türünde olmalıdır.")
        yeni_model = yeni_model.strip()
        if not yeni_model:
            raise ValueError("Model boş bırakılamaz.")
        self._model = yeni_model


    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi


    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self, yeni_kapasite):
        if isinstance(yeni_kapasite, bool) or not isinstance(yeni_kapasite, (int, float)):
            raise TypeError("Batarya kapasitesi sayısal olmalıdır.")
        if yeni_kapasite <= 0:
            raise ValueError("Batarya kapasitesi sıfırdan büyük olmalıdır.")
        self._batarya_kapasitesi = yeni_kapasite


    @property
    def batarya_seviyesi(self):
        return self._batarya_seviyesi


    @batarya_seviyesi.setter
    def batarya_seviyesi(self, yeni_seviye):
        if isinstance(yeni_seviye, bool) or not isinstance(yeni_seviye, (int, float)):
            raise TypeError("Batarya seviyesi sayısal olmalıdır.")
        if not 0 <= yeni_seviye <= 100:
            raise ValueError("Batarya seviyesi 0 ile 100 arasında olmalıdır.")
        self._batarya_seviyesi = yeni_seviye


    @property
    def arac_durumu(self):
        return self._arac_durumu


    @arac_durumu.setter
    def arac_durumu(self, yeni_durum):
        if not isinstance(yeni_durum, str):
            raise TypeError("Araç durumu metin türünde olmalıdır.")
        if not self.durum_gecerli_mi(yeni_durum):
            raise ValueError("Geçersiz araç durumu.")
        self._arac_durumu = yeni_durum


    @property
    def km_basina_tuketim(self):
        return self._km_basina_tuketim


    @km_basina_tuketim.setter
    def km_basina_tuketim(self, yeni_tuketim):
        if isinstance(yeni_tuketim, bool) or not isinstance(yeni_tuketim, (int, float)):
            raise TypeError("Kilometre başına tüketim sayısal olmalıdır.")
        if yeni_tuketim <= 0:
            raise ValueError("Kilometre başına tüketim sıfırdan büyük olmalıdır.")
        self._km_basina_tuketim = yeni_tuketim


    def batarya_tuketilen(self, mesafe):
        if isinstance(mesafe, bool) or not isinstance(mesafe, (int, float)):
            raise TypeError("Mesafe sayısal olmalıdır.")
        if mesafe < 0:
            raise ValueError("Mesafe negatif olamaz.")
        return mesafe * self.km_basina_tuketim


    def mevcut_enerji(self):
        return self.batarya_kapasitesi * self.batarya_seviyesi / 100


    def kalan_batarya_seviyesi(self, mesafe):
        tuketilen_enerji = self.batarya_tuketilen(mesafe)
        kalan_enerji = self.mevcut_enerji() - tuketilen_enerji
        if kalan_enerji < 0:
            return 0
        return kalan_enerji / self.batarya_kapasitesi * 100


    def enerji_tuket(self, tuketilen_kwh):
        if isinstance(tuketilen_kwh, bool) or not isinstance(tuketilen_kwh, (int, float)):
            raise TypeError("Tüketilen enerji sayısal olmalıdır.")
        if tuketilen_kwh < 0:
            raise ValueError("Tüketilen enerji negatif olamaz.")
        kalan_enerji = self.mevcut_enerji() - tuketilen_kwh
        if kalan_enerji < 0:
            kalan_enerji = 0
        self.batarya_seviyesi = round((kalan_enerji / self.batarya_kapasitesi) * 100, 2)
        return self.batarya_seviyesi


    @abstractmethod
    def arac_bilgisi(self):
        pass


    @abstractmethod
    def arac_turu(self):
        pass


    @abstractmethod
    def menzil_hesapla(self):
        pass


    def __eq__(self, diger):
        if not isinstance(diger, AracTemel):
            return NotImplemented
        return self.arac_id == diger.arac_id


    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"arac_id='{self.arac_id}', "
            f"plaka='{self.plaka}', "
            f"model='{self.model}')"
        )

    def batarya_doluluk_durumu(self):
        if self.batarya_seviyesi == 100:
            return "Tam dolu"
        if self.batarya_seviyesi >= 75:
            return "Yuksek"
        if self.batarya_seviyesi >= 40:
            return "Orta"
        if self.batarya_seviyesi > 0:
            return "Dusuk"
        return "Bos"


    def batarya_dolumu_gerekli_mi(self, sinir=20):
        return self.batarya_seviyesi <= sinir


    def enerji_ihtiyaci(self, hedef_seviye=100):
        if hedef_seviye <= self.batarya_seviyesi:
            return 0
        fark = hedef_seviye - self.batarya_seviyesi
        return self.batarya_kapasitesi * fark / 100


    def hedef_menzil_icin_batarya(self, mesafe):
        gereken_enerji = self.batarya_tuketilen(mesafe)
        gereken_seviye = gereken_enerji / self.batarya_kapasitesi * 100
        return gereken_seviye


    def menzil_yeterli_mi(self, mesafe):
        return self.menzil_hesapla() >= mesafe


    def arac_kullanima_hazir_mi(self):
        return self.arac_durumu == "kullanilabilir" and self.batarya_seviyesi > 0


    def arac_batarya_bilgisi(self):
        return {
            "arac_id": self.arac_id,
            "plaka": self.plaka,
            "batarya_seviyesi": self.batarya_seviyesi,
            "mevcut_enerji": self.mevcut_enerji(),
            "doluluk_durumu": self.batarya_doluluk_durumu()
        }


    def __lt__(self, diger):
        if not isinstance(diger, AracTemel):
            return NotImplemented
        return self.menzil_hesapla() < diger.menzil_hesapla()


      
