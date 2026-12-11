from datetime import datetime
from app.modules.module_1 import (
    AracServisi,
    ElektrikliAraba,
    ElektrikliMinibus,
    ElektrikliVan,
)
from app.modules.module_2 import (
    HizliSarjOturumu,
    SarjOturumuRepository,
    SarjOturumuServisi,
)
from app.modules.module_3 import (
    SeferDeposu,
    SeferHatasi,
    SeferServisi,
    TeslimatSeferi,
    YolcuSeferi,
)


# Sefer oncesi aracin uygunlugunu ve tahmini batarya yeterliligini kontrol eder.
def sefer_icin_arac_uygun_mu(arac, sefer):
    if not arac.arac_kullanima_hazir_mi():
        return False, f"Arac kullanima hazir degil (Durum: {arac.arac_durumu}, Batarya: %{arac.batarya_seviyesi})"
    gereken_kwh = sefer.batarya_tuketimi_hesapla()
    if arac.mevcut_enerji() < gereken_kwh:
        return False, f"Yetersiz batarya (Mevcut: {arac.mevcut_enerji():.2f} kWh, Gereken: {gereken_kwh:.2f} kWh)"
    return True, "Arac sefer icin uygun."


# Seferi uygunluk kontrolu ile baslatir ve arac durumunu gunceller.
def entegre_sefer_baslat(arac_servisi, sefer_servisi, sefer_id):
    sefer = sefer_servisi.seferi_getir_veya_hata(sefer_id)
    arac = arac_servisi.arac_idye_gore_bul(sefer.arac_id)
    if arac is None:
        raise SeferHatasi(f"Arac bulunamadi: {sefer.arac_id}")

    uygun_mu, mesaj = sefer_icin_arac_uygun_mu(arac, sefer)
    if not uygun_mu:
        raise SeferHatasi(f"Sefer baslatilamadi ({sefer_id}): {mesaj}")

    arac_servisi.sefere_baslat(arac.arac_id)
    sefer_servisi.seferi_baslat(sefer_id)
    print(f"[BASLATILDI] {sefer.sefer_id} -> Arac: {arac.plaka} ({arac.arac_durumu})")


# Seferi tamamlar, bataryayi dusurur ve seviye dusukse sarj oturumu planlar.
def entegre_sefer_tamamla(arac_servisi, sefer_servisi, sarj_servisi, sefer_id, sarj_esigi=30):
    sefer = sefer_servisi.seferi_getir_veya_hata(sefer_id)
    arac = arac_servisi.arac_idye_gore_bul(sefer.arac_id)
    if arac is None:
        raise SeferHatasi(f"Arac bulunamadi: {sefer.arac_id}")

    tuketilen_kwh = sefer.batarya_tuketimi_hesapla()
    sefer_servisi.seferi_tamamla(sefer_id)
    arac_servisi.seferi_bitir(arac.arac_id, sefer.mesafe_km, tuketilen_kwh=tuketilen_kwh)

    print(
        f"[TAMAMLANDI] {sefer.sefer_id} -> Tuketim: {tuketilen_kwh:.2f} kWh | "
        f"Kalan Batarya: %{arac.batarya_seviyesi}"
    )

    if arac.batarya_dolumu_gerekli_mi(sinir=sarj_esigi):
        oturum_id = f"SRJ-{sefer.sefer_id}"
        oturum = HizliSarjOturumu(
            oturum_id=oturum_id,
            arac_id=arac.arac_id,
            istasyon_adi="Merkez Hizli Sarj Istasyonu",
            oturum_tarihi=datetime(2026, 12, 10, 18, 0),
            baslangic_seviyesi=arac.batarya_seviyesi,
            hedef_seviye=85,
            batarya_kapasitesi=arac.batarya_kapasitesi,
            sarj_gucu=100,
            birim_fiyat=4.5,
            ek_hizmet=25.0,
        )
        sarj_servisi.oturum_planla(oturum)
        arac_servisi.durum_degistir(arac.arac_id, "sarjda")
        print(
            f"[SARJ PLANLANDI] {oturum.oturum_id} -> Arac: {arac.plaka} "
            f"(%{oturum.baslangic_seviyesi} -> %{oturum.hedef_seviye}, "
            f"Tahmini Maliyet: {oturum.maliyet_hesapla():.2f} TL)"
        )
        return oturum
    return None


# Tum modullerin ortak calistigi ana filo senaryosunu yurutur.
def main():
    arac_servisi = AracServisi()
    sarj_deposu = SarjOturumuRepository()
    sarj_servisi = SarjOturumuServisi(sarj_deposu)
    sefer_deposu = SeferDeposu()
    sefer_servisi = SeferServisi(sefer_deposu)

    arac1 = ElektrikliVan("ARC-01", "19ABC123", "Ford E-Transit", 68, 35, "kullanilabilir", 0.22, 1200)
    arac2 = ElektrikliMinibus("ARC-02", "19DEF456", "Mercedes eSprinter", 90, 80, "kullanilabilir", 0.20, 16)
    arac3 = ElektrikliAraba("ARC-03", "19GHI789", "Tesla Model 3", 75, 15, "kullanilabilir", 0.15, 5)

    for arac in (arac1, arac2, arac3):
        arac_servisi.arac_ekle(arac)

    print("=== 1. KAYITLI ARACLAR ===")
    for bilgi in arac_servisi.tum_arac_bilgilerini_getir():
        print(" ", bilgi)

    sefer1 = TeslimatSeferi("SFR-101", "ARC-01", "Ahmet Yilmaz", 40.0, "2026-12-10", 120.0, 4)
    sefer2 = YolcuSeferi("SFR-102", "ARC-02", "Zeynep Kaya", 50.0, "2026-12-10", 12, True)
    sefer3 = TeslimatSeferi("SFR-103", "ARC-03", "Murat Demir", 90.0, "2026-12-10", 80.0, 3)

    for sefer in (sefer1, sefer2, sefer3):
        sefer_servisi.sefer_olustur(sefer)

    print("\n=== 2. SEFER UYGUNLUK KONTROLU VE BASLATMA ===")
    for sefer_id in ("SFR-101", "SFR-102", "SFR-103"):
        try:
            entegre_sefer_baslat(arac_servisi, sefer_servisi, sefer_id)
        except SeferHatasi as hata:
            print(f"[ENGELLENDI] {hata}")

    print("\n=== 3. SEFER TAMAMLAMA VE OTOMATIK SARJ PLANLAMA ===")
    entegre_sefer_tamamla(arac_servisi, sefer_servisi, sarj_servisi, "SFR-101", sarj_esigi=30)
    entegre_sefer_tamamla(arac_servisi, sefer_servisi, sarj_servisi, "SFR-102", sarj_esigi=30)

    print("\n=== 4. SARJ OTURUMU TAMAMLAMA ===")
    if sarj_servisi.oturum_var_mi("SRJ-SFR-101"):
        sarj_servisi.oturum_baslat("SRJ-SFR-101")
        sarj_servisi.oturum_tamamla("SRJ-SFR-101")
        oturum = sarj_deposu.oturum_bul("SRJ-SFR-101")
        arac = arac_servisi.arac_idye_gore_bul(oturum.arac_id)
        arac.batarya_seviyesi = oturum.hedef_seviye
        arac_servisi.durum_degistir(arac.arac_id, "kullanilabilir")
        print(
            f"[SARJ BITTI] {oturum.oturum_id} -> Arac: {arac.plaka} "
            f"Yeni Batarya: %{arac.batarya_seviyesi}, Durum: {arac.arac_durumu}"
        )

    print("\n=== 5. FILO SON DURUM OZETI ===")
    print("Arac Durum Ozeti:", arac_servisi.durum_ozeti())
    print("Sefer Durum Ozeti:", sefer_deposu.durum_ozeti())
    print("Sarj Durum Ozeti:", sarj_servisi.durum_ozeti())


if __name__ == "__main__":
    main()
