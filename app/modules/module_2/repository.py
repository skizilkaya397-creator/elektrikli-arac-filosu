from datetime import datetime
from .base import SarjOturumuTemel


# Sarj oturumlarini sozluk yapisinda saklayan ve sorgulayan depo sinifidir.
class SarjOturumuRepository:

    def __init__(self):
        self._oturumlar = {}

    def oturum_ekle(self, oturum):
        if not isinstance(oturum, SarjOturumuTemel):
            raise TypeError("Geçersiz oturum nesnesi")
        if oturum.oturum_id in self._oturumlar:
            raise ValueError("Bu oturum kimliği zaten kayıtlı")
        self._oturumlar[oturum.oturum_id] = oturum

    def oturum_sil(self, oturum_id):
        if oturum_id not in self._oturumlar:
            raise KeyError("Oturum bulunamadı")
        del self._oturumlar[oturum_id]

    def tum_oturumlari_sil(self):
        self._oturumlar.clear()

    def oturum_bul(self, oturum_id):
        if oturum_id not in self._oturumlar:
            raise KeyError("Oturum bulunamadı")
        return self._oturumlar[oturum_id]

    def oturum_var_mi(self, oturum_id):
        return oturum_id in self._oturumlar

    def tum_oturumlari_listele(self):
        return list(self._oturumlar.values())

    def oturum_sayisi(self):
        return len(self._oturumlar)

    def araca_gore_listele(self, arac_id):
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if oturum.arac_id == arac_id:
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def duruma_gore_listele(self, durum):
        if not SarjOturumuTemel.durum_gecerli_mi(durum):
            raise ValueError("Geçersiz oturum durumu")
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if oturum.durum == durum:
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def istasyona_gore_listele(self, istasyon_adi):
        if not isinstance(istasyon_adi, str) or not istasyon_adi.strip():
            raise ValueError("İstasyon adı geçersiz")
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if oturum.istasyon_adi.lower() == istasyon_adi.strip().lower():
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def tarihe_gore_listele(self, tarih):
        if not isinstance(tarih, datetime):
            raise ValueError("Geçerli bir tarih girilmelidir")
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if oturum.oturum_tarihi.date() == tarih.date():
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def tarih_araligina_gore_listele(self, baslangic, bitis):
        if not isinstance(baslangic, datetime):
            raise ValueError("Başlangıç tarihi geçersiz")
        if not isinstance(bitis, datetime):
            raise ValueError("Bitiş tarihi geçersiz")
        if baslangic > bitis:
            raise ValueError("Başlangıç tarihi bitiş tarihinden büyük olamaz")
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if baslangic <= oturum.oturum_tarihi <= bitis:
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def toplam_maliyet_hesapla(self):
        toplam_maliyet = 0
        for oturum in self._oturumlar.values():
            toplam_maliyet += oturum.maliyet_hesapla()
        return toplam_maliyet

    def araca_gore_toplam_maliyet(self, arac_id):
        toplam_maliyet = 0
        oturumlar = self.araca_gore_listele(arac_id)
        for oturum in oturumlar:
            toplam_maliyet += oturum.maliyet_hesapla()
        return toplam_maliyet

    def toplam_enerji_hesapla(self):
        toplam_enerji = 0
        for oturum in self._oturumlar.values():
            enerji = oturum.enerji_ihtiyaci_hesapla()
            toplam_enerji += enerji
        return toplam_enerji

    def araca_gore_toplam_enerji(self, arac_id):
        toplam_enerji = 0
        oturumlar = self.araca_gore_listele(arac_id)
        for oturum in oturumlar:
            toplam_enerji += oturum.enerji_ihtiyaci_hesapla()
        return toplam_enerji

    def en_yuksek_maliyetli_oturum(self):
        if len(self._oturumlar) == 0:
            return None
        en_yuksek_oturum = None
        en_yuksek_maliyet = -1
        for oturum in self._oturumlar.values():
            maliyet = oturum.maliyet_hesapla()
            if maliyet > en_yuksek_maliyet:
                en_yuksek_maliyet = maliyet
                en_yuksek_oturum = oturum
        return en_yuksek_oturum

    def en_dusuk_maliyetli_oturum(self):
        if len(self._oturumlar) == 0:
            return None
        en_dusuk_oturum = None
        en_dusuk_maliyet = None
        for oturum in self._oturumlar.values():
            maliyet = oturum.maliyet_hesapla()
            if en_dusuk_maliyet is None or maliyet < en_dusuk_maliyet:
                en_dusuk_maliyet = maliyet
                en_dusuk_oturum = oturum
        return en_dusuk_oturum

    def toplam_sarj_suresi(self):
        toplam_sure = 0
        for oturum in self._oturumlar.values():
            toplam_sure += oturum.sure_hesapla()
        return toplam_sure

    def ortalama_sarj_suresi(self):
        if len(self._oturumlar) == 0:
            return 0
        return self.toplam_sarj_suresi() / len(self._oturumlar)

    def durum_istatistikleri(self):
        istatistikler = {}
        for durum in SarjOturumuTemel.GECERLI_DURUMLAR:
            istatistikler[durum] = len(self.duruma_gore_listele(durum))
        return istatistikler

    def arac_istatistikleri(self):
        araclar = {}
        for oturum in self._oturumlar.values():
            arac_id = oturum.arac_id
            if arac_id not in araclar:
                araclar[arac_id] = 0
            araclar[arac_id] += 1
        return araclar

    def istasyon_istatistikleri(self):
        istasyonlar = {}
        for oturum in self._oturumlar.values():
            istasyon = oturum.istasyon_adi
            if istasyon not in istasyonlar:
                istasyonlar[istasyon] = 0
            istasyonlar[istasyon] += 1
        return istasyonlar

    def duruma_gore_toplam_maliyet(self, durum):
        oturumlar = self.duruma_gore_listele(durum)
        toplam = 0
        for oturum in oturumlar:
            toplam += oturum.maliyet_hesapla()
        return toplam

    def duruma_gore_toplam_enerji(self, durum):
        oturumlar = self.duruma_gore_listele(durum)
        toplam = 0
        for oturum in oturumlar:
            toplam += oturum.enerji_ihtiyaci_hesapla()
        return toplam

    def istasyona_gore_toplam_maliyet(self, istasyon_adi):
        oturumlar = self.istasyona_gore_listele(istasyon_adi)
        toplam = 0
        for oturum in oturumlar:
            toplam += oturum.maliyet_hesapla()
        return toplam

    def istasyona_gore_toplam_enerji(self, istasyon_adi):
        oturumlar = self.istasyona_gore_listele(istasyon_adi)
        toplam = 0
        for oturum in oturumlar:
            toplam += oturum.enerji_ihtiyaci_hesapla()
        return toplam

    def araca_gore_durum_istatistikleri(self, arac_id):
        istatistikler = {}
        oturumlar = self.araca_gore_listele(arac_id)
        for durum in SarjOturumuTemel.GECERLI_DURUMLAR:
            sayac = 0
            for oturum in oturumlar:
                if oturum.durum == durum:
                    sayac += 1
            istatistikler[durum] = sayac
        return istatistikler

    def en_cok_oturum_yapilan_arac(self):
        istatistikler = self.arac_istatistikleri()
        if len(istatistikler) == 0:
            return None
        en_cok_oturum = max(istatistikler.values())
        for arac_id, oturum_sayisi in istatistikler.items():
            if oturum_sayisi == en_cok_oturum:
                return arac_id

    def en_cok_kullanilan_istasyon(self):
        istatistikler = self.istasyon_istatistikleri()
        if len(istatistikler) == 0:
            return None
        en_cok_kullanim = max(istatistikler.values())
        for istasyon, kullanim_sayisi in istatistikler.items():
            if kullanim_sayisi == en_cok_kullanim:
                return istasyon

    def tamamlanan_oturum_maliyeti(self):
        return self.duruma_gore_toplam_maliyet("tamamlandi")

    def tamamlanan_oturum_enerjisi(self):
        return self.duruma_gore_toplam_enerji("tamamlandi")
