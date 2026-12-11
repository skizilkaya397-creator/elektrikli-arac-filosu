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


try:
    hizli_oturum = HizliSarjOturumu("OT008","AR008","Merkez İstasyon",datetime.now(),30,80,80,100,3.5,20)
    hesaplanan_maliyet = hizli_oturum.maliyet_hesapla()
    if hesaplanan_maliyet == 160:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    gunes_oturumu = GunesEnerjiliSarjOturumu("OT009","AR009","Güneş İstasyonu",datetime.now(),10,90,70,22,3.5,60)
    hesaplanan_maliyet = gunes_oturumu.maliyet_hesapla()
    if round(hesaplanan_maliyet ,2) == 78.4:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    hizli_oturum = HizliSarjOturumu("OT010","AR010","Merkez İstasyon",datetime.now(),30,80,80,100,3.5,20)
    hizli_oturum.ek_hizmet = -10
    print("Test başarısız")
    basarisiz_test += 1
except ValueError:
    print("Test başarılı")
    basarili_test += 1
try:
    gunes_oturum = GunesEnerjiliSarjOturumu("OT011","AR011","Güneş İstasyonu",datetime.now(),10,90,70,22,3.5,60)
    gunes_oturum.gunes_enerjisi_orani = 120
    print("Test başarısız")
    basarisiz_test += 1
except ValueError:
    print("Test başarılı")
    basarili_test += 1
try:
    yavas_oturum = YavasSarjOturumu("OT012","AR012","Hitit İstasyonu",datetime.now(),20,80,60,11,3.5,True)
    yavas_oturum.gece_tarifesi = "evet"
    print("Test başarısız")
    basarisiz_test += 1
except ValueError:
    print("Test başarılı")
    basarili_test += 1
try:
    if SarjOturumuTemel.durum_gecerli_mi("planlandi"):
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    if not SarjOturumuTemel.durum_gecerli_mi("ucuyor"):
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    durumlar = SarjOturumuTemel.gecerli_durumlari_getir()
    if "tamamlandi" in durumlar and "iptal_edildi" in durumlar:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    repository = SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    repository.oturum_ekle(oturum)
    print("Test başarısız")
    basarisiz_test += 1
except ValueError:
    print("Test başarılı")
    basarili_test += 1
try:
    repository = SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if repository.oturum_sayisi() == 1:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    repository = SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if len(repository.tum_oturumlari_listele()) == 1:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    repository = SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    if repository.oturum_var_mi("OT001"):
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1
try:
    repository = SarjOturumuRepository()
    repository.oturum_ekle(oturum)
    repository.oturum_sil("OT001")
    if repository.oturum_sayisi() == 0:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    analiz_repository = SarjOturumuRepository()

    analiz_oturum1 = YavasSarjOturumu(
        "AN001", "AR001", "Hitit İstasyonu",
        datetime(2026, 12, 6, 14, 0), 20, 80, 60, 11, 3.5, True
    )

    analiz_oturum2 = HizliSarjOturumu(
        "AN002", "AR002", "Merkez İstasyon",
        datetime(2026, 12, 7, 15, 0), 30, 80, 80, 100, 3.5, 20
    )

    analiz_oturum3 = GunesEnerjiliSarjOturumu(
        "AN003", "AR001", "Güneş İstasyonu",
        datetime(2026, 12, 8, 16, 0), 10, 90, 70, 22, 3.5, 60
    )

    analiz_repository.oturum_ekle(analiz_oturum1)
    analiz_repository.oturum_ekle(analiz_oturum2)
    analiz_repository.oturum_ekle(analiz_oturum3)

    analiz_oturum1.oturumu_baslat()
    analiz_oturum1.oturumu_tamamla()

    analiz_oturum2.oturumu_iptal_et()

    analiz_oturum3.oturumu_baslat()
    analiz_oturum3.oturumu_tamamla()

    print("Test verileri hazırlandı")
    basarili_test += 1
except Exception:
    print("Test verileri hazırlanamadı")
    basarisiz_test += 1

try:
    analiz_repository.tum_oturumlari_sil()
    if analiz_repository.oturum_sayisi() == 0:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    analiz_repository.oturum_ekle(analiz_oturum1)
    analiz_repository.oturum_ekle(analiz_oturum2)
    analiz_repository.oturum_ekle(analiz_oturum3)

    if len(analiz_repository.istasyona_gore_listele("Hitit İstasyonu")) == 1:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    if len(analiz_repository.tarihe_gore_listele(datetime(2026, 12, 6))) == 1:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    bulunanlar = analiz_repository.tarih_araligina_gore_listele(
        datetime(2026, 12, 6),
        datetime(2026, 12, 7, 23, 59)
    )

    if len(bulunanlar) == 2:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    analiz_repository.tarih_araligina_gore_listele(
        datetime(2026, 12, 9),
        datetime(2026, 12, 6)
    )
    print("Test başarısız")
    basarisiz_test += 1
except ValueError:
    print("Test başarılı")
    basarili_test += 1

try:
    if round(analiz_repository.toplam_maliyet_hesapla(), 2) == 351.8:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

try:
    if round(analiz_repository.araca_gore_toplam_maliyet("AR001"), 2) == 191.8:
        print("Test başarılı")
        basarili_test += 1
    else:
        print("Test başarısız")
        basarisiz_test += 1
except Exception:
    print("Test başarısız")
    basarisiz_test += 1

print("-----------Test Raporu----------")
print("Başarılı test:", basarili_test)
print("Başarısız test:", basarisiz_test)
