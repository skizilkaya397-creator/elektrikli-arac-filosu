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