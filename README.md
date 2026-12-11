 # Elektrikli Araç Filo Yönetim Sistemi 

Bu proje, elektrikli araç filosunun; araç kayıtları, sefer operasyonları ve şarj oturumları üzerinden nesne yönelimli programlama (OOP) prensipleriyle yönetilmesini sağlar.

## Modül Yapısı
- `app/modules/module_1` (**Araç Yönetim Modülü**): `AracTemel`, `ElektrikliAraba`, `ElektrikliVan`, `ElektrikliMinibus`, `AracServisi`, `AracRepository`
- `app/modules/module_2` (**Şarj Yönetim Modülü**): `SarjOturumuTemel`, `YavasSarjOturumu`, `HizliSarjOturumu`, `GunesEnerjiliSarjOturumu`, `SarjOturumuServisi`, `SarjOturumuRepository`
- `app/modules/module_3` (**Sefer Yönetim Modülü**): `SeferTemeli`, `TeslimatSeferi`, `YolcuSeferi`, `HizmetSeferi`, `SeferServisi`, `SeferDeposu`
- `tests/`: Modül bazlı birim testleri (`test_module_1.py`, `test_module_2.py`, `test_module_3.py`)
- `main.py`: Modüller arası entegrasyon senaryosunu çalıştırır.

## Gereksinimler
- Python 3.10+ (harici kütüphane gerektirmez; standart kütüphane `abc`, `datetime`, `math` kullanır).

## Çalıştırma ve Testler
Proje kök dizininde:

```bash
python main.py
python -m tests.test_module_1
python -m tests.test_module_2
python -m tests.test_module_3
```
