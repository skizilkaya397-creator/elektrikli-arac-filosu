from abc import ABC,abstractmethod
class AracTemel(ABC):
    def __init__(self,arac_id,plaka,model,batarya_kapasitesi,batarya_seviyesi,arac_durumu):
        self.arac_id=arac_id
        self.plaka=plaka
        self.model=model
        self.batarya_kapasitesi=batarya_kapasitesi
        self.batarya_seviyesi=batarya_seviyesi
        self.arac_durumu=arac_durumu
        
    @classmethod
    def arac_sayisini_getir(cls):
        return cls.olusturulan_arac_sayisi
    
    @classmethod
    def arac_sayisini_sifirla(cls):
        cls.olusturulan_arac_sayisi = 0
        return cls.olusturulan_arac_sayisi
        
    @property
    def arac_id(self):
        return self._arac_id
    @arac_id.setter
    def arac_id(self,yeni):
        if type(yeni) is not int or yeni<=0:
            raise ValueError("araç id si pozitif tam sayı olmalı")
        self._arac_id=yeni
        
    @property
    def plaka(self):
        return self._plaka
    @plaka.setter
    def plaka(self,yeni):
        if not isinstance(yeni,str) or not yeni.strip():
            raise ValueError("plaka boş olmayan bir metin olmalı")
        self._plaka=yeni.strip()
        
    @property
    def model(self):
        return self._model 
    @model.setter
    def model(self,yeni):
        if not isinstance(yeni,str) or not yeni.strip():
            raise ValueError("model boş olmayan bir metin olmalı")
        self._model=yeni.strip()
        
    @property
    def batarya_seviyesi(self):
        return self._batarya_seviyesi
    @batarya_seviyesi.setter
    def batarya_seviyesi(self,yeni):
        if type(yeni) is not int or not 0<=yeni<=100:
            raise ValueError("batarya seviyesi 0-100 arasında olmalı")
        self._batarya_seviyesi=yeni
        
    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi
    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self,deger):
        if type(deger) is not int or deger<=0:
            raise ValueError("batarya kapasitesi pozitif tam sayı olmalı") 
        self._batarya_kapasitesi=deger
        
    @staticmethod
    def durumlar_listesi():
        return ("kullanılabilir", "seferde", "sarjda", "bakimda")

    @staticmethod
    def durum_gecerli_mi(durum):
        return durum in AracTemel.durumlar_listesi()

    @property
    def arac_durumu(self):
        return self._arac_durumu
    @arac_durumu.setter
    def arac_durumu(self, durum):
        if not AracTemel.durum_gecerli_mi(durum):
            raise ValueError("girilen durum degeri yanlis")
        self._arac_durumu = durum
        
    @property
    def km_basina_tuketim(self):
        return self._km_basina_tuketim
    @km_basina_tuketim.setter
    def km_basina_tuketim(self,yeni):
        if not isinstance(yeni,(int,float)) or yeni<=0 or isinstance(yeni,bool):
            raise ValueError("km basina tuketim pozitif sayi olmali")
        self._km_basina_tuketim=yeni
        
    @abstractmethod
    def menzil_hesapla(self): #batarya kapasitesi ve seviyesini kullanacak,tahmini menzili km cinsinden hesaplayacak
        pass
    @abstractmethod
    def arac_bilgisi(self):
        pass
        
    def batarya_tuketilen(self, mesafe):
        if  not isinstance(mesafe,(int,float)) or mesafe<=0 or isinstance(mesafe,bool):
            raise ValueError("mesafe pozitif sayi olmali")
        return mesafe * self.km_basina_tuketim 

    def mevcut_enerji(self):
        return (self.batarya_seviyesi*self.batarya_kapasitesi)/100
    
    def kalan_batarya_seviyesi(self,mesafe):
        if self.mevcut_enerji()<self.batarya_tuketilen(mesafe):
            raise ValueError("mevcut enerjiniz tuketilen enerjiden az olamaz")
        kalan_enerji=self.mevcut_enerji() - self.batarya_tuketilen(mesafe)
        return (kalan_enerji / self.batarya_kapasitesi) * 100
        
    def __lt__(self, diger):
        if not isinstance(diger,AracTemel):
            return NotImplemented
        return self.menzil_hesapla()<diger.menzil_hesapla()
      
