from .base import AracTemel


# Arac kayitlarini yonetmek icin depo sinifidir.
class AracRepository:


    def arac_ekle(self, araclar, arac):
        if not isinstance(arac, AracTemel):
            raise TypeError("Yalnızca geçerli araç nesneleri eklenebilir.")
        for mevcut_arac in araclar:
            if mevcut_arac.arac_id == arac.arac_id:
                raise ValueError("Bu ID değerine sahip araç zaten kayıtlı.")
            if mevcut_arac.plaka == arac.plaka:
                raise ValueError("Bu plakaya sahip araç zaten kayıtlı.")
        araclar.append(arac)
        return arac

    def arac_sil(self, araclar, arac_id):
        arac = self.arac_idye_gore_bul(araclar, arac_id)
        if arac is None:
            raise ValueError("Silinecek araç bulunamadı.")
        araclar.remove(arac)
        return arac

    def arac_idye_gore_bul(self, araclar, arac_id):
        for arac in araclar:
            if arac.arac_id == arac_id:
                return arac
        return None

    def plakaya_gore_arac_bul(self, araclar, plaka):
        for arac in araclar:
            if arac.plaka == plaka:
                return arac
        return None

    def duruma_gore_filtrele(self, araclar, durum):
        if not AracTemel.durum_gecerli_mi(durum):
            raise ValueError("Geçersiz araç durumu.")
        return [arac for arac in araclar if arac.arac_durumu == durum]

    def ture_gore_filtrele(self, araclar, tur):
        return [arac for arac in araclar if arac.arac_turu() == tur]

    def tum_araclari_getir(self, araclar):
        return araclar.copy()

    def arac_sayisini_getir(self, araclar):
        return len(araclar)

    def depo_bos_mu(self, araclar):
        return len(araclar) == 0


