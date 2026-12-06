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