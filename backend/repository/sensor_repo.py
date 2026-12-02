from sqlalchemy.orm  import Session
from backend.models.sensor import Sensor, SensorPrm
from backend.schemas.sensor import SensorBase, SensorCreate, SensorPrmCreate, SensorUpdate


def get_sensors(db:Session) -> list[Sensor]:
    print(db.query(Sensor).all())
    return list(db.query(Sensor).all())


def get_sensor(db: Session, sensor_id: int) -> Sensor | None:
    return db.get(Sensor, sensor_id)

def create_sensor(db:Session, data:SensorCreate)->Sensor:
    sensor = Sensor(**data.model_dump())
    db.add(sensor)
    db.commit()
    db.refresh(sensor)
    return sensor


def update_sensor(db: Session, sensor_id: int, data: SensorUpdate) -> Sensor | None:
    sensor = db.get(Sensor, sensor_id)
    if sensor is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(sensor, field, value)
    db.commit()
    db.refresh(sensor)
    return sensor


def delete_sensor(db: Session, sensor_id: int) -> bool:
    sensor = db.get(Sensor, sensor_id)
    if sensor is None:
        return False
    db.delete(sensor)
    db.commit()
    return True


def create_sensor_prm(db:Session, data:SensorPrmCreate)->SensorPrm:
    prm = SensorPrm(**data.model_dump())
    db.add(prm)
    db.commit()
    db.refresh(prm)
    return prm   
    
