from abc import ABC,abstractmethod
class AracTemel(ABC):
    def __init__(self,arac_id,plaka,model,batarya_kapasitesi,batarya_seviyesi,arac_durumu):
        self.arac_id=arac_id
        self.plaka=plaka
        self.model=model
        self.batarya_kapasitesi=batarya_kapasitesi
        self.batarya_seviyesi=batarya_seviyesi
        self.arac_durumu=arac_durumu
        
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
        
    @property
    def arac_durumu(self):
        return self._arac_durumu
    @arac_durumu.setter
    def arac_durumu(self,durum):
        durumlar=("kullanılabilir","seferde","sarjda","bakimda")
        if durum not in durumlar:
            raise ValueError("girilen durum degeri yanlis")
        self._arac_durumu=durum
        
    @abstractmethod
    def menzil_hesapla(self): #batarya kapasitesi ve seviyesini kullanacak,tahmini menzili km cinsinden hesaplayacak
        pass
    @abstractmethod
    def arac_bilgisi(self):
        pass
      
