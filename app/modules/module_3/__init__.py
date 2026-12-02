# Sefer yönetim modülünün temel sınıfını, hata sınıfını ve durum sabitlerini dışarı açar.
from .base import GECERLI_DURUMLAR, IZINLI_GECISLER, SeferHatasi, SeferTemeli

# Alt sefer sınıflarını ve sefer servis sınıfını dışarı açar.
from .implementations import (
    HizmetSeferi,
    SeferServisi,
    TeslimatSeferi,
    YolcuSeferi,
)

# Sefer kayıtlarını saklayan ve filtreleyen repository sınıfını dışarı açar.
from .repository import SeferDeposu