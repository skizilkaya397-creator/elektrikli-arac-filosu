from .base import SarjOturumuTemel

class YavasSarjOturumu(SarjOturumuTemel):

    def __init__(self,oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,
                birim_fiyat,gece_tarifesi):

        super().__init__(oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye)

        self.batarya_kapasitesi=batarya_kapasitesi
        self.sarj_gucu=sarj_gucu
        self.birim_fiyat=birim_fiyat
        self.gece_tarifesi=gece_tarifesi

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

    @property
    def gece_tarifesi(self):
        return self._gece_tarifesi

    @gece_tarifesi.setter
    def gece_tarifesi(self,deger):
        if not isinstance(deger,bool):
            raise ValueError("Gece tarifesi True veya False olmalı")
        self._gece_tarifesi=deger

    def sure_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        return enerji / self.sarj_gucu * 60

    def maliyet_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        maliyet=enerji * self.birim_fiyat
        if self.gece_tarifesi:
            return maliyet - maliyet * 0.10
        return maliyet


class HizliSarjOturumu(SarjOturumuTemel):

    def __init__(self,oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,
                birim_fiyat):
        
        super().__init__(oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye)
        self.batarya_kapasitesi=batarya_kapasitesi
        self.sarj_gucu=sarj_gucu
        self.birim_fiyat=birim_fiyat
        self.ek_hizmet=20

    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi
    
    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Batarya kapasitesi sayısal olmalı")
        if deger<=0:
            raise ValueError("Batraya kapasitesi 0'dan büyük olmalı")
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

    @property
    def ek_hizmet(self):
        return self._ek_hizmet

    @ek_hizmet.setter
    def ek_hizmet(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Ek hizmet bedeli sayısal olmalı")
        if deger<0:
            raise ValueError("Ek hizmet bedeli negatif olamaz")
        self._ek_hizmet=deger

    def sure_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        return enerji / self.sarj_gucu * 60

    def maliyet_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        return enerji * self.birim_fiyat + self.ek_hizmet


class GunesEnerjiliSarjOturumu(SarjOturumuTemel):

    def __init__(self,oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,
                birim_fiyat,gunes_enerjisi_orani):
        
        super().__init__(oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye)
        
        self.batarya_kapasitesi=batarya_kapasitesi
        self.sarj_gucu=sarj_gucu
        self.birim_fiyat=birim_fiyat
        self.gunes_enerjisi_orani=gunes_enerjisi_orani

    @property
    def batarya_kapasitesi(self):
        return self._batarya_kapasitesi
    
    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Batarya kapasitesi sayısal olmalı")
        if deger<=0:
            raise ValueError("Batraya kapasitesi 0'dan büyük olmalı")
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

    @property
    def gunes_enerjisi_orani(self):
        return self._gunes_enerjisi_orani

    @gunes_enerjisi_orani.setter
    def gunes_enerjisi_orani(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Güneş enejisi oranı sayısal olmalı")
        if  not 0<= deger <=100:
            raise ValueError("Güneş enerjisi oranı 0-100 arasında olmalı ")
        self._gunes_enerjisi_orani=deger

    def sure_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        return enerji / self.sarj_gucu * 60 

    def maliyet_hesapla(self):
        enerji=SarjOturumuTemel.enerji_hesapla(self.batarya_kapasitesi,
            self.baslangic_seviyesi,self.hedef_seviye)
        sebeke_enerjisi= enerji * ((100-self.gunes_enerjisi_orani)/100)
        return sebeke_enerjisi * self.birim_fiyat