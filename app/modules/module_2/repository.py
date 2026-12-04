from .base import SarjOturumuTemel

class SarjOturumuRepository:
    def __init__(self):
        self._oturumlar={}

    def oturum_ekle(self,oturum):
        if not isinstance(oturum,SarjOturumuTemel):
            raise TypeError("Geçersiz oturum nesnesi")
        if oturum.oturum_id in self._oturumlar:
            raise ValueError("Bu oturum kimliği zaten kayıtlı")
        self._oturumlar[oturum.oturum_id]=oturum

    def oturum_sil(self,oturum_id):
        if oturum_id  not in self._oturumlar:
            raise KeyError("Oturum bulunamadı")
        del self._oturumlar[oturum_id]

    def oturum_bul(self,oturum_id):
        if oturum_id not in self._oturumlar:
            raise KeyError("Oturum bulunamadı")
        return self._oturumlar[oturum_id]
    
    def araca_gore_listele(self,arac_id):
        bulunan_oturumlar=[]
        for oturum in self._oturumlar.values():
            if oturum.arac_id==arac_id:
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar

    def duruma_gore_listele(self, durum):
        if durum not in SarjOturumuTemel.GECERLI_DURUMLAR:
            raise ValueError("Geçersiz oturum durumu")
        bulunan_oturumlar = []
        for oturum in self._oturumlar.values():
            if oturum.durum == durum:
                bulunan_oturumlar.append(oturum)
        return bulunan_oturumlar
