# Elektrikli Araç Filo Yönetim Sistemi
**EV Fleet Management System**

## 1. Proje Hakkında

Bu proje, elektrikli araç filosunun araç kayıtları, sefer operasyonları ve şarj oturumları üzerinden nesne yönelimli programlama (OOP) prensipleri kullanılarak yönetilmesini sağlar.

Proje üç ana modülden oluşmaktadır:
- Araç Yönetim Modülü
- Şarj Yönetim Modülü
- Sefer Yönetim Modülü

## 2. Ekip Bilgileri

**Ekip No:** 06  
**Ekip Adı:** ATATEK1

| Öğrenci | GitHub Kullanıcı Adı | Sorumlu Olduğu Modül |
|---|---|---|
| Süleyman Kızılkaya | skizilkaya397-creator | Module 2 – Şarj Yönetimi |
| Efe Timur | efetimur | Module 1 – Araç Yönetimi |
| Enes Erdoğan | eneseerdogan | Module 3 – Sefer Yönetimi |

## 3. Modül Yapısı ve Görev Dağılımı

### Module 1 – Araç Yönetimi
**Sorumlu:** Efe Timur

Dosyalar:
- `base.py`
- `implementations.py`
- `repository.py`
- `demo.py`
- `__init__.py`
- `tests/test_module_1.py`

Sınıflar:
- `AracTemel`
- `ElektrikliAraba`
- `ElektrikliVan`
- `ElektrikliMinibus`
- `AracServisi`
- `AracRepository`

### Module 2 – Şarj Yönetimi
**Sorumlu:** Süleyman Kızılkaya

Dosyalar:
- `base.py`
- `implementations.py`
- `repository.py`
- `demo.py`
- `__init__.py`
- `tests/test_module_2.py`

Sınıflar:
- `SarjOturumuTemel`
- `YavasSarjOturumu`
- `HizliSarjOturumu`
- `GunesEnerjiliSarjOturumu`
- `SarjOturumuServisi`
- `SarjOturumuRepository`

### Module 3 – Sefer Yönetimi
**Sorumlu:** Enes Erdoğan

Dosyalar:
- `base.py`
- `implementations.py`
- `repository.py`
- `demo.py`
- `__init__.py`
- `tests/test_module_3.py`

Sınıflar:
- `SeferTemeli`
- `TeslimatSeferi`
- `YolcuSeferi`
- `HizmetSeferi`
- `SeferServisi`
- `SeferDeposu`

### Ortak Dosyalar

- `main.py`: Üç modülün birlikte çalışmasını sağlayan entegrasyon senaryosu.
- `README.md`: Proje açıklaması ve kullanım bilgileri.
- `github.txt`: GitHub depo ve ekip bilgileri.

## 4. Bağımlılıklar

- Python 3.10 veya üzeri
- Harici Python kütüphanesi gerektirmez.
- Python standart kütüphanesinden `abc`, `datetime` ve `math` modülleri kullanılmaktadır.

## 5. Kurulum

Projeyi GitHub üzerinden klonlayınız:

```bash
git clone https://github.com/skizilkaya397-creator/elektrikli-arac-filosu.git
```

Proje klasörüne giriniz:

```bash
cd elektrikli-arac-filosu
```

## 6. Projeyi Çalıştırma

Ana entegrasyon senaryosunu çalıştırmak için:

```bash
python main.py
```

## 7. Modül Demolarını Çalıştırma

Araç Yönetimi:

```bash
python -m app.modules.module_1.demo
```

Şarj Yönetimi:

```bash
python -m app.modules.module_2.demo
```

Sefer Yönetimi:

```bash
python -m app.modules.module_3.demo
```

## 8. Testleri Çalıştırma

Araç Yönetimi testleri:

```bash
python -m tests.test_module_1
```

Şarj Yönetimi testleri:

```bash
python -m tests.test_module_2
```

Sefer Yönetimi testleri:

```bash
python -m tests.test_module_3
```

## 9. Modüller Arası Entegrasyon

Projenin ana senaryosunda araçlar sisteme kaydedilir, araçlar için sefer işlemleri gerçekleştirilir ve sefer tamamlandıktan sonra ihtiyaç duyulan araçlar için otomatik şarj oturumu planlanır.

Böylece araç, sefer ve şarj modülleri birlikte çalışır.

## 10. GitHub Deposu

[Elektrikli Araç Filo Yönetim Sistemi – GitHub](https://github.com/skizilkaya397-creator/elektrikli-arac-filosu)

