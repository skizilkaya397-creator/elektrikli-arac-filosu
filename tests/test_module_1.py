from .implementations import (
    ElektrikliAraba,
    ElektrikliVan,
    ElektrikliMinibus,
    AracServisi
)
from .repository import AracRepository


def test_arac_olusturma(araclar):
    print("--- Araç Oluşturma Testi ---")

    for arac in araclar:
        try:
            if arac.arac_id == 1 and arac.plaka:
                print(f"BAŞARILI: {type(arac).__name__} oluşturuldu.")
            else:
                print(f"BAŞARISIZ: {type(arac).__name__} bilgileri hatalı.")

        except Exception as hata:
            print(f"BAŞARISIZ: {hata}")


def test_gecersiz_batarya(araclar):
    print("--- Geçersiz Batarya Testi ---")

    for arac in araclar:
        try:
            arac.batarya_seviyesi = 120
            print(f"BAŞARISIZ: {type(arac).__name__} geçersiz bataryayı kabul etti.")

        except ValueError:
            print(f"BAŞARILI: {type(arac).__name__} geçersiz bataryayı reddetti.")

        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_durum_degistirme(araclar):
    print("--- Durum Değiştirme Testi ---")

    for arac in araclar:
        try:
            repository = AracRepository()
            servis = AracServisi(repository)

            servis.yeni_arac_ekle(arac)
            sonuc = servis.arac_durumu_guncelle(1, "seferde")

            if sonuc and arac.arac_durumu == "seferde":
                print(f"BAŞARILI: {type(arac).__name__} durumu değiştirildi.")
            else:
                print(f"BAŞARISIZ: {type(arac).__name__} durumu değiştirilemedi.")

        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


def test_repository(araclar):
    print("--- Repository Testi ---")

    for arac in araclar:
        try:
            repository = AracRepository()

            ekleme = repository.arac_ekle(arac)
            bulunan = repository.arac_getir(1)

            if ekleme and bulunan is arac:
                print(f"BAŞARILI: {type(arac).__name__} eklendi ve bulundu.")
            else:
                print(f"BAŞARISIZ: {type(arac).__name__} ekleme veya bulma işlemi hatalı.")

            silme = repository.arac_sil(1)

            if silme and repository.arac_getir(1) is None:
                print(f"BAŞARILI: {type(arac).__name__} silindi.")
            else:
                print(f"BAŞARISIZ: {type(arac).__name__} silinemedi.")

        except Exception as hata:
            print(f"BEKLENMEYEN HATA: {hata}")


if __name__ == "__main__":

    araclar = [
        ElektrikliAraba(
            1, "19ABC123", "Tesla Model 3",
            75, 90, "kullanılabilir", 0.15, 5
        ),
        ElektrikliVan(
            1, "19VAN123", "Elektrikli Van",
            100, 90, "kullanılabilir", 0.20, 500
        ),
        ElektrikliMinibus(
            1, "19MIN123", "Elektrikli Minibüs",
            120, 90, "kullanılabilir", 0.25, 20
        )
    ]

    test_arac_olusturma(araclar)
    test_gecersiz_batarya(araclar)
    test_durum_degistirme(araclar)
    test_repository(araclar)

