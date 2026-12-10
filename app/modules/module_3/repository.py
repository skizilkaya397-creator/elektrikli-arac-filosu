from .base import GECERLI_DURUMLAR, SeferHatasi, SeferTemeli

class SeferDeposu:
    def __init__(self):
        self._seferler = []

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
        if not isinstance(arac_id, str) or arac_id.strip() == "":
            raise SeferHatasi("arac_id bos olmayan metin olmalidir.")
        aranan_arac = arac_id.strip()
        bulunanlar = []
        for sefer in self._seferler:
            if sefer.arac_id == aranan_arac:
                bulunanlar.append(sefer)
        return bulunanlar

    def surucuye_gore_getir(self, surucu_adi):
        if not isinstance(surucu_adi, str) or surucu_adi.strip() == "":
            raise SeferHatasi("surucu_adi bos olmayan metin olmalidir.")
        aranan_surucu = surucu_adi.strip().lower()
        bulunanlar = []
        for sefer in self._seferler:
            if sefer.surucu_adi.lower() == aranan_surucu:
                bulunanlar.append(sefer)
        return bulunanlar

    def duruma_gore_getir(self, durum):
        if not isinstance(durum, str) or durum not in GECERLI_DURUMLAR:
            raise SeferHatasi("Gecersiz durum degeri: " + str(durum))
        bulunanlar = []
        for sefer in self._seferler:
            if sefer.durum == durum:
                bulunanlar.append(sefer)
        return bulunanlar

    def tarihe_gore_getir(self, sefer_tarihi):
        if not isinstance(sefer_tarihi, str) or sefer_tarihi.strip() == "":
            raise SeferHatasi("sefer_tarihi bos olmayan metin olmalidir.")
        aranan_tarih = sefer_tarihi.strip()
        bulunanlar = []
        for sefer in self._seferler:
            if sefer.sefer_tarihi == aranan_tarih:
                bulunanlar.append(sefer)
        return bulunanlar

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
        if isinstance(min_km, bool) or isinstance(max_km, bool):
            raise SeferHatasi("Mesafe sinirlari mantiksal deger olamaz.")
        if not isinstance(min_km, (int, float)) or not isinstance(max_km, (int, float)):
            raise SeferHatasi("Mesafe sinirlari sayisal olmalidir.")
        if min_km < 0 or max_km < 0:
            raise SeferHatasi("Mesafe sinirlari negatif olamaz.")
        if min_km > max_km:
            raise SeferHatasi("min_km degeri max_km degerinden buyuk olamaz.")

        bulunanlar = []
        for sefer in self._seferler:
            if min_km <= sefer.mesafe_km <= max_km:
                bulunanlar.append(sefer)
        return bulunanlar

    def arac_ve_duruma_gore_getir(self, arac_id, durum):
        if not isinstance(durum, str) or durum not in GECERLI_DURUMLAR:
            raise SeferHatasi("Gecersiz durum degeri: " + str(durum))
        arac_seferleri = self.araca_gore_getir(arac_id)

        sonuc = []
        for sefer in arac_seferleri:
            if sefer.durum == durum:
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