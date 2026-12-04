class ElektrikliAraba(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,koltuk_sayisi,km_basina_tuketim):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu)
        self.koltuk_sayisi=koltuk_sayisi
        self.km_basina_tuketim=km_basina_tuketim

    @property
    def koltuk_sayisi(self):
        return self._koltuk_sayisi
    @koltuk_sayisi.setter
    def koltuk_sayisi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("koltuk sayısı pozitif tam sayı olmalı")
        self._koltuk_sayisi=yeni

    @property
    def km_basina_tuketim(self):
        return self._km_basina_tuketim
    @km_basina_tuketim.setter
    def km_basina_tuketim(self,yeni):
        if not isinstance(yeni,(int,float)) or yeni<=0 or isinstance(yeni,bool):
            raise ValueError("km basina tuketim pozitif sayi olmali")
        self._km_basina_tuketim=yeni

    def menzil_hesapla(self):
        return ((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)*self.km_basina_tuketim
    def arac_bilgisi(self):
            return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:{self.batarya_seviyesi}- koltuk sayisi:{self.koltuk_sayisi}- tahmini menzil:{self.menzil_hesapla()}km"
    
class ElektrikliVan(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,yuk_kapasitesi,km_basina_tuketim):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu)
        self.yuk_kapasitesi=yuk_kapasitesi
        self.km_basina_tuketim=km_basina_tuketim

    @property
    def km_basina_tuketim(self):
        return self._km_basina_tuketim
    @km_basina_tuketim.setter
    def km_basina_tuketim(self,yeni):
        if not isinstance(yeni,(int,float)) or yeni<=0 or isinstance(yeni,bool):
            raise ValueError("km basina tuketim pozitif sayi olmali")
        self._km_basina_tuketim=yeni

    @property
    def yuk_kapasitesi(self):
        return self._yuk_kapasitesi
    @yuk_kapasitesi.setter
    def yuk_kapasitesi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("yuk kapasitesi pozitif tam sayi olmali")
        self._yuk_kapasitesi=yeni

    def menzil_hesapla(self):
        return ((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)*self.km_basina_tuketim
    def arac_bilgisi(self):
        return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:{self.batarya_seviyesi}- yuk kapasitesi:{self.yuk_kapasitesi}- tahmini menzil:{self.menzil_hesapla()}km"
    
class ElektrikliMinibus(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,yolcu_kapasitesi,km_basina_tuketim):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu)
        self.yolcu_kapasitesi=yolcu_kapasitesi
        self.km_basina_tuketim=km_basina_tuketim

    @property
    def yolcu_kapasitesi(self):
        return self._yolcu_kapasitesi
    @yolcu_kapasitesi.setter
    def yolcu_kapasitesi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("yolcu kapasitesi pozitif tam sayi olmali")
        self._yolcu_kapasitesi=yeni

    @property
    def km_basina_tuketim(self):
        return self._km_basina_tuketim
    @km_basina_tuketim.setter
    def km_basina_tuketim(self,yeni):
        if not isinstance(yeni,(int,float)) or yeni<=0 or isinstance(yeni,bool):
            raise ValueError("km basina tuketim pozitif sayi olmali")
        self._km_basina_tuketim=yeni

    def menzil_hesapla(self):
        return ((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)*self.km_basina_tuketim
    def arac_bilgisi(self):
        return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:{self.batarya_seviyesi}- yolcu kapasitesi:{self.yolcu_kapasitesi}- tahmini menzil:{self.menzil_hesapla()}km"
