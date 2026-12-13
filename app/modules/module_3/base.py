import math
from abc import ABC, abstractmethod


# Sefer modulu ozel istisna sinifidir.
class SeferHatasi(Exception):
    pass


GECERLI_DURUMLAR = ("planlandi", "aktif", "tamamlandi", "iptal_edildi")

IZINLI_GECISLER = {
    "planlandi": {"aktif", "iptal_edildi"},
    "aktif": {"tamamlandi", "iptal_edildi"},
    "tamamlandi": set(),
    "iptal_edildi": set(),
}


def _metin_dogrula(deger, alan_adi):
    if not isinstance(deger, str):
        raise SeferHatasi(f"{alan_adi} metin olmalidir.")
    temiz_deger = deger.strip()
    if temiz_deger == "":
        raise SeferHatasi(f"{alan_adi} bos olamaz.")
    return temiz_deger


def _sayi_dogrula(deger, alan_adi, sadece_tam_sayi=False, min_deger=None, dahil_mi=False):
    if isinstance(deger, bool):
        raise SeferHatasi(f"{alan_adi} mantiksal deger olamaz.")
    beklenen_tipler = int if sadece_tam_sayi else (int, float)
    if not isinstance(deger, beklenen_tipler):
        tip_metni = "tam sayi" if sadece_tam_sayi else "sayisal"
        raise SeferHatasi(f"{alan_adi} {tip_metni} olmalidir.")
    if isinstance(deger, float) and not math.isfinite(deger):
        raise SeferHatasi(f"{alan_adi} sonlu bir sayi olmalidir.")
    if min_deger is not None:
        gecersiz = (deger < min_deger) if dahil_mi else (deger <= min_deger)
        if gecersiz:
            if dahil_mi:
                raise SeferHatasi(f"{alan_adi} en az {min_deger} olmalidir.")
            raise SeferHatasi(f"{alan_adi} {min_deger} degerinden buyuk olmalidir.")
    return deger


class SeferTemeli(ABC):
    def __init__(self, sefer_id, arac_id, surucu_adi, mesafe_km, sefer_tarihi, durum="planlandi"):
        self.sefer_id = sefer_id
        self.arac_id = arac_id
        self.surucu_adi = surucu_adi
        self.mesafe_km = mesafe_km
        self.sefer_tarihi = sefer_tarihi
        self.durum = durum
    
    @staticmethod
    def durum_gecerli_mi(durum):
        return durum in GECERLI_DURUMLAR

    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(**veri)

    @staticmethod
    def dakikayi_saate_cevir(dakika):
        return round(dakika / 60, 2)

    @property
    def sefer_id(self):
        return self._sefer_id

    @sefer_id.setter
    def sefer_id(self, deger):
        self._sefer_id = _metin_dogrula(deger, "sefer_id")

    @property
    def arac_id(self):
        return self._arac_id

    @arac_id.setter
    def arac_id(self, deger):
        self._arac_id = _metin_dogrula(deger, "arac_id")

    @property
    def surucu_adi(self):
        return self._surucu_adi

    @surucu_adi.setter
    def surucu_adi(self, deger):
        self._surucu_adi = _metin_dogrula(deger, "surucu_adi")

    @property
    def mesafe_km(self):
        return self._mesafe_km

    @mesafe_km.setter
    def mesafe_km(self, deger):
        self._mesafe_km = _sayi_dogrula(deger, "mesafe_km", min_deger=0, dahil_mi=False)

    @property
    def sefer_tarihi(self):
        return self._sefer_tarihi

    @sefer_tarihi.setter
    def sefer_tarihi(self, deger):
        if deger is None:
            raise SeferHatasi("sefer_tarihi bos olamaz.")
        if isinstance(deger, str) and deger.strip() == "":
            raise SeferHatasi("sefer_tarihi bos metin olamaz.")
        self._sefer_tarihi = deger

    @property
    def durum(self):
        return self._durum

    @durum.setter
    def durum(self, yeni_durum):
        if yeni_durum not in GECERLI_DURUMLAR:
            raise SeferHatasi(f"Gecersiz sefer durumu: {yeni_durum}")
        mevcut_durum = getattr(self, "_durum", None)
        if mevcut_durum is not None and yeni_durum != mevcut_durum:
            izinli_hedefler = IZINLI_GECISLER[mevcut_durum]
            if yeni_durum not in izinli_hedefler:
                raise SeferHatasi(
                    f"Durum gecisine izin verilmiyor: {mevcut_durum} -> {yeni_durum}"
                )
        self._durum = yeni_durum

    @abstractmethod
    def batarya_tuketimi_hesapla(self):
        pass

    @abstractmethod
    def tahmini_sure_dakika(self):
        pass

    def ozet_bilgi(self):
        return (
            f"Sefer [{self.sefer_id}] | Arac: {self.arac_id} | "
            f"Surucu: {self.surucu_adi} | Mesafe: {self.mesafe_km} km | Durum: {self.durum}"
        )
