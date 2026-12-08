class ElektrikliAraba(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim,koltuk_sayisi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim)
        self.koltuk_sayisi=koltuk_sayisi
        
    @property
    def koltuk_sayisi(self):
        return self._koltuk_sayisi
    @koltuk_sayisi.setter
    def koltuk_sayisi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("koltuk sayısı pozitif tam sayı olmalı")
        self._koltuk_sayisi=yeni
        
    def menzil_hesapla(self):
        return round((((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)/self.km_basina_tuketim),2)
    def arac_bilgisi(self):
        return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:%{self.batarya_seviyesi}- koltuk sayisi:{self.koltuk_sayisi}- tahmini menzil:{self.menzil_hesapla()}km"
    
class ElektrikliVan(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim,yuk_kapasitesi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim)
        self.yuk_kapasitesi=yuk_kapasitesi
        
    @property
    def yuk_kapasitesi(self):
        return self._yuk_kapasitesi
    @yuk_kapasitesi.setter
    def yuk_kapasitesi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("yuk kapasitesi pozitif tam sayi olmali")
        self._yuk_kapasitesi=yeni

    def menzil_hesapla(self):
        return round((((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)/self.km_basina_tuketim),2)
    def arac_bilgisi(self):
        return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:%{self.batarya_seviyesi}- yuk kapasitesi:{self.yuk_kapasitesi}- tahmini menzil:{self.menzil_hesapla()}km"
    
class ElektrikliMinibus(AracTemel):
    def __init__(self, arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim,yolcu_kapasitesi):
        super().__init__(arac_id, plaka, model, batarya_kapasitesi, batarya_seviyesi, arac_durumu,km_basina_tuketim)
        self.yolcu_kapasitesi=yolcu_kapasitesi
        
    @property
    def yolcu_kapasitesi(self):
        return self._yolcu_kapasitesi
    @yolcu_kapasitesi.setter
    def yolcu_kapasitesi(self,yeni):
        if type(yeni) is not int or  yeni<=0:
            raise ValueError("yolcu kapasitesi pozitif tam sayi olmali")
        self._yolcu_kapasitesi=yeni
        
    def menzil_hesapla(self):
        return round((((self.batarya_kapasitesi * self.batarya_seviyesi) / 100)/self.km_basina_tuketim),2)
    def arac_bilgisi(self):
        return f"arac ıd:{self.arac_id} - plaka:{self.plaka}- model:{self.model}- batarya seviyesi:%{self.batarya_seviyesi}- yolcu kapasitesi:{self.yolcu_kapasitesi}- tahmini menzil:{self.menzil_hesapla()}km"

class AracServisi:
    def __init__(self,repository):
        self.repository=repository # örn: repo = AracRepository() servis = AracServisi(repo)

    def yeni_arac_ekle(self,arac): # arac burda bir nesne
        if not isinstance(arac,AracTemel):
            raise TypeError("geçersiz araç türü")
        mevcut_arac=self.repository.arac_getir(arac.arac_id)
        if mevcut_arac is None:
            self.repository.arac_ekle(arac)
            return True
        return False
        
    def arac_sil(self,arac_id):
        arac=self.repository.arac_getir(arac_id)
        if arac is None:
            return False
        return self.repository.arac_sil(arac.arac_id)
    
    def plaka_guncelle(self, arac_id, yeni_plaka):
        arac = self.repository.arac_getir(arac_id)
        if arac is None:
            return False
        arac_plaka = self.repository.plakaya_gore_arac_getir(yeni_plaka)
        if arac_plaka is not None and arac_plaka.arac_id != arac_id:
            return False
        arac.plaka = yeni_plaka
        return True
    
    def arac_durumu_guncelle(self,arac_id,arac_durumu):
        arac=self.repository.arac_getir(arac_id)
        if arac is None:
            return False
        if not  AracTemel.durum_gecerli_mi(arac_durumu):
            return False
        arac.arac_durumu=arac_durumu
        return True
    
    def duruma_gore_arac_getir(self,durum):
        if not AracTemel.durum_gecerli_mi(durum):
            return False
        return self.repository.duruma_gore_araclari_getir(durum)
    
    def plakaya_gore_arac_getir(self,plaka):
        if  not isinstance(plaka,str) or not plaka.strip():
            return False
        return self.repository.plakaya_gore_arac_getir(plaka.strip())

    def arac_turune_gore_getir(self,tur):
        if not issubclass(tur,AracTemel): #neden issubclass çünkü tur bir sınıf ismi , nesne değil
            return False
        return self.repository.arac_turune_gore_getir(tur)
    
    def dusuk_bataryali_araclari_getir(self,esik_deger):
        if type(esik_deger) is not int or not 0<=esik_deger<=100:
            return False
        araclar=[]
        for i in self.repository.tum_araclari_getir():
            if i.batarya_seviyesi<esik_deger:
                araclar.append(i)
        return araclar        

