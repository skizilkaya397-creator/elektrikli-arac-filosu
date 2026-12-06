from datetime import datetime
from .implementations import (YavasSarjOturumu,
                              HizliSarjOturumu,
                              GunesEnerjiliSarjOturumu,
                              SarjOturumuServisi)

from .repository import SarjOturumuRepository
nesne1=YavasSarjOturumu("OT001","ARAC001","Hitit İstasyonu",
datetime(2026,12,6,14,0),20,80,60,11,3.5,True)

repository=SarjOturumuRepository()
servis=SarjOturumuServisi(repository)

servis.oturum_planla(nesne1)

print("Oturum başarıyla planlandı!")
print("Oturum ID:", nesne1.oturum_id)
print("Durum:", nesne1.durum)

servis.oturum_baslat("OT001")

print("\nOturum başlatıldı!")
print("Yeni durum:", nesne1.durum)
sure = servis.sure_hesapla("OT001")
maliyet = servis.maliyet_hesapla("OT001")

print("\nŞarj Bilgileri")
print("Tahmini süre:", sure, "dakika")
print("Şarj maliyeti:", maliyet, "TL")

servis.oturum_tamamla("OT001")

print("\nOturum tamamlandı!")
print("Son durum:", nesne1.durum)

nesne2=HizliSarjOturumu("OT002","ARAC002","Merkez İstasyon",
datetime(2026,12,6,15,0),30,80,80,100,3.5,20)

servis.oturum_planla(nesne2)

print("\nHızlı şarj oturumu planlandı!")
print("Oturum ID:", nesne2.oturum_id)
print("Durum:", nesne2.durum)

servis.oturum_baslat("OT002")

print("\nOturum başlatıldı!")
print("Yeni durum:", nesne2.durum)
sure = servis.sure_hesapla("OT002")
maliyet = servis.maliyet_hesapla("OT002")

print("\nŞarj Bilgileri")
print("Tahmini süre:", sure, "dakika")
print("Şarj maliyeti:", maliyet, "TL")

servis.oturum_iptal_et("OT002")

print("\nOturum iptal edildi!")
print("Son durum:", nesne2.durum)

nesne3=GunesEnerjiliSarjOturumu("OT003","ARAC003","Güneş İstasyonu",
datetime(2026,12,6,16,0),10,90,70,22,3.5,60)

servis.oturum_planla(nesne3)

print("Oturum başarıyla planlandı!")
print("Oturum ID:", nesne3.oturum_id)
print("Durum:", nesne3.durum)

servis.oturum_baslat("OT003")

print("\nOturum başlatıldı!")
print("Yeni durum:", nesne3.durum)
sure = servis.sure_hesapla("OT003")
maliyet = servis.maliyet_hesapla("OT003")

print("\nŞarj Bilgileri")
print("Tahmini süre:", sure, "dakika")
print("Şarj maliyeti:", maliyet, "TL")

servis.oturum_tamamla("OT003")

print("\nOturum tamamlandı!")
print("Son durum:", nesne3.durum)


print("\nARAC001 Şarj Geçmişi")

gecmis = servis.arac_gecmisini_getir("ARAC001")

for oturum in gecmis:
    print("Oturum ID:", oturum.oturum_id)
    print("İstasyon:", oturum.istasyon_adi)
    print("Durum:", oturum.durum)

print("\nTamamlanan Oturumlar")

tamamlananlar = repository.duruma_gore_listele("tamamlandi")

for oturum in tamamlananlar:
    print(oturum.oturum_id)

print("\nİptal Edilen Oturumlar")

iptal_edilenler = repository.duruma_gore_listele("iptal_edildi")

for oturum in iptal_edilenler:
    print(oturum.oturum_id)
