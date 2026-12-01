from abc import ABC, abstractmethod
from datetime import datetime

class ChargingSessionBase(ABC):
    VALID_STATUSES=("planned","charging","completed","cancelled")
    def __init__(self,session_id,vehicle_id,
                station_name,session_date,
                start_level,target_level):

        if not isinstance(session_id,str) or not session_id.strip():
            raise ValueError("Oturum kimliği boş olamaz")
        self._session_id=session_id.strip()

        if not isinstance(vehicle_id,str) or not vehicle_id.strip():
            raise ValueError("Araç kimliği boş olamaz")
        self._vehicle_id=vehicle_id.strip()

        self.station_name=station_name  
        self.session_date=session_date
        self.validate_battery_level(start_level)
        self.validate_battery_level(target_level)

        if target_level<=start_level:
            raise ValueError("Hedef değer başlangıç değerinden küçük olamaz")

        self._start_level=start_level
        self._target_level=target_level
        self._status="planned"

    @property
    def session_id(self):
        return self._session_id

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def station_name(self):
        return self._station_name

    @station_name.setter
    def station_name(self,deger):
        if not isinstance(deger,str) or not deger.strip():
            raise ValueError("İstasyon adı boş ve metin olamaz")
        self._station_name=deger.strip()

    @property
    def session_date(self):
        return self._session_date

    @session_date.setter
    def session_date(self,deger):
        if not isinstance(deger,datetime):
            raise ValueError("Geçersiz tarih")
        self._session_date=deger

    @property
    def start_level(self):
        return self._start_level

    @start_level.setter
    def start_level(self,deger):
        if isinstance(deger, bool) or not isinstance(deger, (int, float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0<= deger <= 100:
            raise ValueError("Başlangıç0- 100 arasında olmalı")
        if deger >= self.target_level:
            raise ValueError("Başlangıç değeri hedeften büyük olamaz")
        self._start_level=deger

    @property
    def target_level(self):
        return self._target_level

    @target_level.setter
    def target_level(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0<= deger <= 100:
            raise ValueError("Hedef 0-100 arasında olamlı")
        if self.start_level>=deger:
            raise ValueError("Hedef değer başlangıç değerinden büyük olmalı")
        self._target_level=deger

    @property
    def status(self):
        return self._status

    def start_session(self):
        if self._status!= "planned":
            raise ValueError("Yanlız planan oturum başlar")
        self._status="charging"

    def complete_session(self):
        if self._status!="charging":
            raise ValueError("Yanlız şarj edilen oturum tamamlanır")
        self._status="completed"

    def cancel_session(self):
        if self._status not in ("planned","charging"):
            raise ValueError("Bu oturum iptal edilemez")
        self._status="cancelled"
    
    @abstractmethod
    def calculate_duration(self):
        pass

    @abstractmethod
    def calculate_cost(self):
        pass

    @classmethod
    def get_valid_statuses(cls):
        return cls.VALID_STATUSES

    @classmethod
    def is_valid_status(cls, status):
        return status in cls.VALID_STATUSES
    
    @staticmethod
    def validate_battery_level(level):
        if isinstance(level, bool) or not isinstance(level, (int, float)):
            raise ValueError("Batarya seviyesi sayısal olmalıdır")
        if not 0 <= level <= 100:
            raise ValueError("Batarya seviyesi 0 ile 100 arasında olmalıdır")
        return True

    @staticmethod
    def calculate_energy(battery_capacity,start_level,target_level):
        if isinstance(battery_capacity,bool) or not isinstance(battery_capacity,(int,float)):
            raise ValueError("Batarya kapasitesi sayısal olmalıdır")
        if battery_capacity <=0:
            raise ValueError("Batarya kapasitesi 0 dan büyük olmalı")
        ChargingSessionBase.validate_battery_level(start_level)
        ChargingSessionBase.validate_battery_level(target_level)
        if target_level<start_level:
            raise ValueError("Hedef seviye başlangıçtan küçük olamaz")
        return battery_capacity*(target_level-start_level)/100


# Class method
print(ChargingSessionBase.get_valid_statuses())

print(ChargingSessionBase.is_valid_status("charging"))

# Static method
print(ChargingSessionBase.validate_battery_level(75))

# Enerji hesabı
print(ChargingSessionBase.calculate_energy(60, 20, 80))

# Sonuç: 36.0 kWh