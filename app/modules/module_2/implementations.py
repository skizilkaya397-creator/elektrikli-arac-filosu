from .base import SarjOturumuTemel

class YavasSarjOturumu(SarjOturumuTemel):

    GECE_INDIRIM_ORANI = 0.10

    def __init__(self,oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,
                birim_fiyat,gece_tarifesi):

        super().__init__(oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,birim_fiyat)

        self.gece_tarifesi=gece_tarifesi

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
            return maliyet - maliyet * YavasSarjOturumu.GECE_INDIRIM_ORANI
        return maliyet


class HizliSarjOturumu(SarjOturumuTemel):

    def __init__(self,oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,
                birim_fiyat,ek_hizmet):
        
        super().__init__(oturum_id,arac_id,
                istasyon_adi,oturum_tarihi,
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,birim_fiyat)

        self.ek_hizmet=ek_hizmet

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
                baslangic_seviyesi,hedef_seviye,
                batarya_kapasitesi,sarj_gucu,birim_fiyat)
        
        self.gunes_enerjisi_orani=gunes_enerjisi_orani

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

class SarjOturumuServisi:

    def __init__(self,repository):
        self.repository=repository

    def oturum_baslat(self,oturum_id):
        oturum=self.repository.oturum_bul(oturum_id)
        oturum.oturumu_baslat()

    def oturum_tamamla(self,oturum_id):
        oturum=self.repository.oturum_bul(oturum_id)
        oturum.oturumu_tamamla()

    def oturum_iptal_et(self,oturum_id):
        oturum=self.repository.oturum_bul(oturum_id)
        oturum.oturumu_iptal_et()

    def sure_hesapla(self,oturum_id):
        oturum=self.repository.oturum_bul(oturum_id)
        return oturum.sure_hesapla()

    def maliyet_hesapla(self,oturum_id):
        oturum=self.repository.oturum_bul(oturum_id)
        return oturum.maliyet_hesapla()

    def arac_gecmisini_getir(self,arac_id):
        oturumlar=self.repository.araca_gore_listele(arac_id)
        return oturumlar

    def oturum_planla(self,oturum):
        self.repository.oturum_ekle(oturum)



if __name__ == "__main__":

    from datetime import datetime

    yavas = YavasSarjOturumu(
        "OT001", "ARAC001", "Hitit İstasyonu",
        datetime(2026, 12, 5, 14, 0),
        20, 80, 60, 11, 3.5, True
    )

    hizli = HizliSarjOturumu(
        "OT002", "ARAC002", "Merkez İstasyonu",
        datetime(2026, 12, 5, 15, 0),
        30, 80, 80, 100, 3.5, 20
    )

    gunes = GunesEnerjiliSarjOturumu(
        "OT003", "ARAC003", "Güneş İstasyonu",
        datetime(2026, 12, 5, 16, 0),
        10, 90, 70, 22, 3.5, 60
    )

    oturumlar = [yavas, hizli, gunes]

    for oturum in oturumlar:
        print("\nOturum:", oturum.oturum_id)
        print("Durum:", oturum.durum)
        print("Süre:", oturum.sure_hesapla(), "dakika")
        print("Maliyet:", oturum.maliyet_hesapla(), "TL")

    print("\nÜç şarj türü de başarıyla oluşturuldu!")
