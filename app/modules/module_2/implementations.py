from .base import SarjOturumuTemel


# Gece tarifesi destegi sunan yavas sarj oturumu sinifidir.
class YavasSarjOturumu(SarjOturumuTemel):
    GECE_INDIRIM_ORANI = 0.10

    def __init__(self, oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat, gece_tarifesi):
        super().__init__(oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat)
        self.gece_tarifesi = gece_tarifesi

    @property
    def gece_tarifesi(self):
        return self._gece_tarifesi

    @gece_tarifesi.setter
    def gece_tarifesi(self, deger):
        if not isinstance(deger, bool):
            raise ValueError("Gece tarifesi True veya False olmalı.")
        self._gece_tarifesi = deger

    def sure_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        return enerji / self.sarj_gucu * 60

    def maliyet_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        maliyet = self.maliyet_hesapla_genel(enerji, self.birim_fiyat)
        if self.gece_tarifesi:
            indirim = maliyet * self.GECE_INDIRIM_ORANI
            maliyet -= indirim
        return maliyet


# Ek hizmet bedeli iceren hizli sarj oturumu sinifidir.
class HizliSarjOturumu(SarjOturumuTemel):

    def __init__(self, oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat, ek_hizmet):
        super().__init__(oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat)
        self.ek_hizmet = ek_hizmet

    @property
    def ek_hizmet(self):
        return self._ek_hizmet

    @ek_hizmet.setter
    def ek_hizmet(self, deger):
        if not self.sayisal_mi(deger) or deger < 0:
            raise ValueError("Ek hizmet bedeli sıfır veya pozitif bir sayı olmalı.")
        self._ek_hizmet = deger

    def sure_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        return enerji / self.sarj_gucu * 60

    def maliyet_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        enerji_maliyeti = self.maliyet_hesapla_genel(enerji, self.birim_fiyat)
        return enerji_maliyeti + self.ek_hizmet


# Gunes enerjisi katki oranina gore hesaplama yapan oturum sinifidir.
class GunesEnerjiliSarjOturumu(SarjOturumuTemel):


    def __init__(self, oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat, gunes_enerjisi_orani):
        super().__init__(oturum_id, arac_id, istasyon_adi, oturum_tarihi, baslangic_seviyesi, hedef_seviye, batarya_kapasitesi, sarj_gucu, birim_fiyat)
        self.gunes_enerjisi_orani = gunes_enerjisi_orani


    @property
    def gunes_enerjisi_orani(self):
        return self._gunes_enerjisi_orani


    @gunes_enerjisi_orani.setter
    def gunes_enerjisi_orani(self, deger):
        if not self.sayisal_mi(deger):
            raise ValueError("Güneş enerjisi oranı sayısal olmalı.")
        if not 0 <= deger <= 100:
            raise ValueError("Güneş enerjisi oranı 0-100 arasında olmalı.")
        self._gunes_enerjisi_orani = deger


    def sure_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        return enerji / self.sarj_gucu * 60


    def maliyet_hesapla(self):
        enerji = self.enerji_ihtiyaci_hesapla()
        sebeke_orani = 100 - self.gunes_enerjisi_orani
        sebeke_enerjisi = enerji * (sebeke_orani / 100)
        return self.maliyet_hesapla_genel(sebeke_enerjisi, self.birim_fiyat)


# Sarj oturumlarinin yasam dongusunu ve raporlarini yoneten servis sinifidir.
class SarjOturumuServisi:


    def __init__(self, repository):
        self.repository = repository


    def oturum_planla(self, oturum):
        self.repository.oturum_ekle(oturum)
        return oturum


    def oturum_baslat(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        oturum.oturumu_baslat()


    def oturum_tamamla(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        oturum.oturumu_tamamla()


    def oturum_iptal_et(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        oturum.oturumu_iptal_et()


    def sure_hesapla(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        return oturum.sure_hesapla()


    def maliyet_hesapla(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        return oturum.maliyet_hesapla()


    def arac_gecmisini_getir(self, arac_id):
        return self.repository.araca_gore_listele(arac_id)


    def oturum_bilgisi_getir(self, oturum_id):
        oturum = self.repository.oturum_bul(oturum_id)
        return oturum.oturum_ozeti_getir()


    def oturum_var_mi(self, oturum_id):
        return self.repository.oturum_var_mi(oturum_id)


    def sure_metni(self, oturum_id):
        dakika = self.sure_hesapla(oturum_id)
        saat = int(dakika // 60)
        kalan_dakika = round(dakika % 60, 2)
        if saat == 0:
            return str(kalan_dakika) + " dakika"
        return str(saat) + " saat " + str(kalan_dakika) + " dakika"


    def durum_ozeti(self):
        return self.repository.durum_istatistikleri()


    def toplam_gelir(self):
        toplam = 0
        oturumlar = self.repository.tum_oturumlari_listele()
        for oturum in oturumlar:
            if oturum.durum == "tamamlandi":
                toplam += oturum.maliyet_hesapla()
        return toplam


    def arac_toplam_maliyet(self, arac_id):
        return self.repository.araca_gore_toplam_maliyet(arac_id)


    def arac_toplam_enerji(self, arac_id):
        return self.repository.araca_gore_toplam_enerji(arac_id)
