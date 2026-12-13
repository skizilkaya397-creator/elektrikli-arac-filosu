from .base import GECERLI_DURUMLAR, SeferHatasi, SeferTemeli, _metin_dogrula, _sayi_dogrula


# Sefer kayitlarini liste yapisinda saklayan ve sorgulayan depo sinifidir.
class SeferDeposu:
    def __init__(self):
        self._seferler = []

    @classmethod
    def seferlerle_olustur(cls, seferler):
        depo = cls()
        for sefer in seferler:
            depo.ekle(sefer)
        return depo

    def _durum_dogrula(self, durum):
        if not isinstance(durum, str) or durum not in GECERLI_DURUMLAR:
            raise SeferHatasi("Gecersiz durum degeri: " + str(durum))
        return durum

    def _metne_gore_filtrele(self, deger, alan_adi, eslesme_fonksiyonu):
        temiz_deger = _metin_dogrula(deger, alan_adi)
        bulunanlar = []
        for sefer in self._seferler:
            if eslesme_fonksiyonu(sefer, temiz_deger):
                bulunanlar.append(sefer)
        return bulunanlar

    def tumunu_getir(self):
        return list(self._seferler)

    def sefer_sayisi(self):
        return len(self._seferler)

    def ekle(self, sefer):
        if not isinstance(sefer, SeferTemeli):
            raise SeferHatasi("Sadece SeferTemeli turevi nesneler eklenebilir.")
        mevcut = self.id_ile_bul(sefer.sefer_id)
        if mevcut is not None:
            raise SeferHatasi("Bu sefer_id zaten kayitli: " + sefer.sefer_id)
        self._seferler.append(sefer)
        return sefer

    def id_ile_bul(self, sefer_id):
        if not isinstance(sefer_id, str):
            return None
        aranan_id = sefer_id.strip()
        for sefer in self._seferler:
            if sefer.sefer_id == aranan_id:
                return sefer
        return None

    def id_ile_sil(self, sefer_id):
        silinecek = self.id_ile_bul(sefer_id)
        if silinecek is None:
            raise SeferHatasi("Silinecek sefer bulunamadi: " + str(sefer_id))
        self._seferler.remove(silinecek)
        return True

    def araca_gore_getir(self, arac_id):
        return self._metne_gore_filtrele(
            arac_id,
            "arac_id",
            lambda sefer, aranan: sefer.arac_id == aranan,
        )

    def surucuye_gore_getir(self, surucu_adi):
        return self._metne_gore_filtrele(
            surucu_adi,
            "surucu_adi",
            lambda sefer, aranan: sefer.surucu_adi.lower() == aranan.lower(),
        )

    def duruma_gore_getir(self, durum):
        gecerli_durum = self._durum_dogrula(durum)
        bulunanlar = []
        for sefer in self._seferler:
            if sefer.durum == gecerli_durum:
                bulunanlar.append(sefer)
        return bulunanlar

    def tarihe_gore_getir(self, sefer_tarihi):
        return self._metne_gore_filtrele(
            sefer_tarihi,
            "sefer_tarihi",
            lambda sefer, aranan: str(sefer.sefer_tarihi) == aranan,
        )

    def tarih_araligina_gore_getir(self, baslangic_tarihi, bitis_tarihi):
        baslangic = _metin_dogrula(str(baslangic_tarihi), "baslangic_tarihi")
        bitis = _metin_dogrula(str(bitis_tarihi), "bitis_tarihi")
        if baslangic > bitis:
            raise SeferHatasi("Baslangic tarihi bitis tarihinden buyuk olamaz.")
        return [
            sefer for sefer in self._seferler
            if baslangic <= str(sefer.sefer_tarihi) <= bitis
        ]

    def durum_ozeti(self):
        ozet = {}
        for durum in GECERLI_DURUMLAR:
            ozet[durum] = 0
        for sefer in self._seferler:
            ozet[sefer.durum] = ozet[sefer.durum] + 1
        return ozet

    def temizle(self):
        self._seferler.clear()

    def mesafe_araligina_gore_getir(self, min_km, max_km):
        alt_sinir = _sayi_dogrula(min_km, "min_km", min_deger=0, dahil_mi=True)
        ust_sinir = _sayi_dogrula(max_km, "max_km", min_deger=0, dahil_mi=True)
        if alt_sinir > ust_sinir:
            raise SeferHatasi("min_km degeri max_km degerinden buyuk olamaz.")

        bulunanlar = []
        for sefer in self._seferler:
            if alt_sinir <= sefer.mesafe_km <= ust_sinir:
                bulunanlar.append(sefer)
        return bulunanlar

    def arac_ve_duruma_gore_getir(self, arac_id, durum):
        gecerli_durum = self._durum_dogrula(durum)
        arac_seferleri = self.araca_gore_getir(arac_id)

        sonuc = []
        for sefer in arac_seferleri:
            if sefer.durum == gecerli_durum:
                sonuc.append(sefer)
        return sonuc

    def toplam_mesafe_km(self):
        toplam = 0.0
        for sefer in self._seferler:
            toplam = toplam + sefer.mesafe_km
        return round(toplam, 2)

    def ortalama_mesafe_km(self):
        adet = len(self._seferler)
        if adet == 0:
            return 0.0
        toplam = self.toplam_mesafe_km()
        return round(toplam / adet, 2)

    def _siralama_anahtari(self, sefer):
        kimlik = sefer.sefer_id.strip().lower()
        if "-" in kimlik:
            parcalar = kimlik.rsplit("-", 1)
            if parcalar[1].isdigit():
                return (parcalar[0], int(parcalar[1]), kimlik)
        return (kimlik, 0, kimlik)

    def id_ye_gore_sirali_getir(self, azalan=False):
        if not isinstance(azalan, bool):
            raise SeferHatasi("azalan parametresi True veya False olmalidir.")
        kopya = list(self._seferler)
        kopya.sort(key=self._siralama_anahtari, reverse=azalan)
        return kopya