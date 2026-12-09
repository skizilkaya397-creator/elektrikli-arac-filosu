from datetime import datetime
from app.modules.module_2.base import SarjOturumuTemel
from app.modules.module_2.implementations import (YavasSarjOturumu,
    HizliSarjOturumu,GunesEnerjiliSarjOturumu,SarjOturumuServisi)
from app.modules.module_2.repository import SarjOturumuRepository

basarili_test=0
basarisiz_test=0
try:
    oturum=YavasSarjOturumu("OT001","AR001","Hitit Şarj İstasyonu",
        datetime.now(),20,80,60,11,3.5,True)
    if oturum.oturum_id=="OT001":
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    YavasSarjOturumu("OT002", "AR002", "Hitit Şarj İstasyonu",
        datetime.now(), 20, 10, 60, 11, 3.5, True)
    basarisiz_test+=1
    print("Test başarısız")
except ValueError:
    basarili_test+=1
    print("Test başarılı")

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if repository.oturum_bul("OT001").oturum_id=="OT001":
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_bul("OT999")
except KeyError:
    print("Test başarılı")
    basarili_test+=1
else:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    repository.oturum_sil("OT001")
    repository.oturum_bul("OT001")
except KeyError:
    print("Test başarılı")
    basarili_test+=1
else:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if len(repository.araca_gore_listele("AR001"))==1:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if len(repository.araca_gore_listele("AR999"))==0:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if len(repository.duruma_gore_listele("planlandi"))==1:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    repository.duruma_gore_listele("ucuyor")
except ValueError:
    print("Test başarılı")
    basarili_test+=1
else:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    servis.oturum_planla(oturum)
    if repository.oturum_bul("OT001").oturum_id=="OT001":
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    repository.oturum_ekle(oturum)
    servis.oturum_baslat("OT001")
    if oturum.durum =="sarj_ediliyor":
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    tamamlama_oturumu = YavasSarjOturumu("OT007", "AR007",
        "Hitit Şarj İstasyonu",datetime.now(), 20, 80, 60,
        11, 3.5, True)
    repository = SarjOturumuRepository()
    servis = SarjOturumuServisi(repository)
    repository.oturum_ekle(tamamlama_oturumu)
    servis.oturum_baslat("OT007")
    servis.oturum_tamamla("OT007")
    if tamamlama_oturumu.durum == "tamamlandi":
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    iptal_oturumu=YavasSarjOturumu("OT003", "AR003",
        "Hitit Şarj İstasyonu",datetime.now(), 20, 80,
        60, 11, 3.5, True)
    repository.oturum_ekle(iptal_oturumu)
    servis.oturum_iptal_et("OT003")
    if iptal_oturumu.durum=="iptal_edildi":
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    oturum_sure=YavasSarjOturumu("OT004", "AR004",
        "Hitit Şarj İstasyonu",datetime.now(), 20, 80,
        60, 11, 3.5, True)
    repository.oturum_ekle(oturum_sure)
    hesaplanan_sure=servis.sure_hesapla("OT004")
    if hesaplanan_sure>0:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    oturum_maliyet=YavasSarjOturumu("OT005", "AR005",
        "Hitit Şarj İstasyonu",datetime.now(), 20, 80,
        60, 11, 3.5, True)
    repository.oturum_ekle(oturum_maliyet)
    donen_maliyet=servis.maliyet_hesapla("OT005")
    if donen_maliyet>0:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1
try:
    repository=SarjOturumuRepository()
    servis=SarjOturumuServisi(repository)
    oturum_gecmis=YavasSarjOturumu("OT006", "AR006",
        "Hitit Şarj İstasyonu",datetime.now(), 20, 80,
        60, 11, 3.5, True)
    repository.oturum_ekle(oturum_gecmis)
    arac_gecmisi=servis.arac_gecmisini_getir("AR006")
    if len(arac_gecmisi)==1:
        print("Test başarılı")
        basarili_test+=1
    else:
        print("Test başarısız")
        basarisiz_test+=1
except Exception:
    print("Test başarısız")
    basarisiz_test+=1

print("-----------Test Raporu----------")
print("Başarılı test:", basarili_test)
print("Başarısız test:", basarisiz_test)
