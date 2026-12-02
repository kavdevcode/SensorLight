from fastapi import HTTPException
from sqlalchemy.orm import Session
from backend.repository import sensor_repo
from backend.schemas.sensor import SensorCreate, SensorPrmCreate, SensorPrmCreateId, SensorUpdate

def list_sensors(db:Session):
    print("---------------")
    return sensor_repo.get_sensors(db)

def sensor_by_id(db:Session, sensor_id):
    sensor = sensor_repo.get_sensor(db, sensor_id)
    if sensor is None:
        raise HTTPException(status_code=404, detail="not found")
    return sensor


def create_sensor(db:Session, data: SensorCreate):
    return sensor_repo.create_sensor(db, data)


def delete_sensor(db: Session, sensor_id: int):
    if not sensor_repo.delete_sensor(db, sensor_id):
        raise HTTPException(status_code=404, detail="Sensor not found")

def create_sensor_prm(db:Session, data:SensorPrmCreate):
    sensor = sensor_repo.get_sensor(db, data.sensor_id)
    if sensor is None:
        raise HTTPException(status_code=404, detail="Sensor not found")
    return sensor_repo.create_sensor_prm(db, data)


def create_sensor_prm_id(db: Session, sensor_id:int, data: SensorPrmCreateId):
    p = SensorPrmCreate(
        sensor_id=sensor_id,
        tag = data.tag,
        name = data.name,
        unit = data.unit
    )
    return create_sensor_prm(db, p)


def update_sensor(db: Session, sensor_id: int, data: SensorUpdate):
    sensor = sensor_repo.update_sensor(db, sensor_id, data)
    if sensor is None:
        raise HTTPException(status_code=404, detail="Sensor not found")
    return sensor
