from abc import ABC, abstractmethod

class SeferHatasi(Exception):
    pass

GECERLI_DURUMLAR = ("planlandi", "aktif", "tamamlandi", "iptal_edildi")

IZINLI_GECISLER = {
    "planlandi": {"aktif", "iptal_edildi"},
    "aktif": {"tamamlandi", "iptal_edildi"},
    "tamamlandi": set(),
    "iptal_edildi": set(),
}

class SeferTemeli(ABC):
    def __init__(self, sefer_id, arac_id, surucu_adi, mesafe_km, sefer_tarihi, durum="planlandi"):
        self.sefer_id = sefer_id
        self.arac_id = arac_id
        self.surucu_adi = surucu_adi
        self.mesafe_km = mesafe_km
        self.sefer_tarihi = sefer_tarihi
        self.durum = durum
        
    @property
    def sefer_id(self):
        return self._sefer_id

    # Sefer kimliğinin boş olmayan bir metin olduğunu kontrol eder.
    @sefer_id.setter
    def sefer_id(self, deger):
        if not isinstance(deger, str):
            raise SeferHatasi("sefer_id metin olmalidir.")
        temiz_deger = deger.strip()
        if temiz_deger == "":
            raise SeferHatasi("sefer_id bos olamaz.")
        self._sefer_id = temiz_deger

    @property
    def arac_id(self):
        return self._arac_id

    @arac_id.setter
    def arac_id(self, deger):
        if not isinstance(deger, str):
            raise SeferHatasi("arac_id metin olmalidir.")
        temiz_deger = deger.strip()
        if temiz_deger == "":
            raise SeferHatasi("arac_id bos olamaz.")
        self._arac_id = temiz_deger

    @property
    def surucu_adi(self):
        return self._surucu_adi

    @surucu_adi.setter
    def surucu_adi(self, deger):
        if not isinstance(deger, str):
            raise SeferHatasi("surucu_adi metin olmalidir.")
        temiz_deger = deger.strip()
        if temiz_deger == "":
            raise SeferHatasi("surucu_adi bos olamaz.")
        self._surucu_adi = temiz_deger

    @property
    def mesafe_km(self):
        return self._mesafe_km

    # Sefer mesafesinin sıfırdan büyük bir sayı olduğunu kontrol eder.
    @mesafe_km.setter
    def mesafe_km(self, deger):
        if isinstance(deger, bool):
            raise SeferHatasi("mesafe_km mantiksal deger olamaz.")
        if not isinstance(deger, (int, float)):
            raise SeferHatasi("mesafe_km sayisal olmalidir.")
        if deger <= 0:
            raise SeferHatasi("mesafe_km sifirdan buyuk olmalidir.")
        self._mesafe_km = deger

    # Sefer tarihini döndürür.
    @property
    def sefer_tarihi(self):
        return self._sefer_tarihi

    # Sefer tarihinin boş olmadığını kontrol eder.
    @sefer_tarihi.setter
    def sefer_tarihi(self, deger):
        if deger is None:
            raise SeferHatasi("sefer_tarihi bos olamaz.")
        if isinstance(deger, str) and deger.strip() == "":
            raise SeferHatasi("sefer_tarihi bos metin olamaz.")
        self._sefer_tarihi = deger

    # Seferin güncel durumunu döndürür.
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
