from .base import AracTemel
class AracRepository:
    def __init__(self):
        self.araclar=[]

    def arac_ekle(self,arac): #arac burda bir nesne
        if not isinstance(arac,AracTemel):
            raise TypeError
        for nesne in self.araclar:
            if nesne.arac_id==arac.arac_id:
                return False
        self.araclar.append(arac)
        return True
    
    def arac_sil(self,arac_id):
        for nesne in self.araclar:
            if nesne.arac_id==arac_id:
                self.araclar.remove(nesne)
                return True
        return False

    def arac_getir(self,arac_id):
        for nesne in self.araclar:
            if arac_id==nesne.arac_id:
                return nesne
        return None

    def tum_araclari_getir(self):
        return self.araclar.copy()

    def arac_sayisi(self):
        return len(self.araclar)

    def repository_bos_mu(self):
        if not self.araclar:
            return True
        return False

    def plakaya_gore_arac_getir(self,plaka):
        for nesne in self.araclar:
            if nesne.plaka==plaka:
                return nesne
        return None
    
    def duruma_gore_araclari_getir(self, durum):
        uygun_durumlar=[]
        for nesne in self.araclar:
            if nesne.arac_durumu==durum:
                uygun_durumlar.append(nesne)
        return uygun_durumlar
    
    def modele_gore_araclari_getir(self,model):
        uygun_modeller=[]
        for nesne in self.araclar:
            if nesne.model==model:
                uygun_modeller.append(nesne)
        return uygun_modeller
    
    def arac_turune_gore_getir(self,arac_turu):
        uygun_turler=[]
        for nesne in self.araclar:
            if isinstance(nesne,arac_turu):
                uygun_turler.append(nesne)
        return uygun_turler
