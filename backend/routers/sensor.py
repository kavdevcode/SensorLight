from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.services import sensor_svr
from backend.schemas.sensor import SensorBase, SensorCreate, SensorResponse, SensorPrmCreate,SensorPrmResponse, SensorPrmCreateId, SensorUpdate

router = APIRouter(prefix="/sensor", tags=["sensor"])


@router.get("/", response_model=list[SensorResponse])
def list_sensors(db: Session = Depends(get_db)):
    return sensor_svr.list_sensors(db)


@router.get("/{sensor_id}", response_model=SensorResponse)
def sensor_id(sensor_id:int, db: Session = Depends(get_db)):
    return sensor_svr.sensor_by_id(db, sensor_id)


@router.post("/", response_model=SensorBase)
def sensor_create(data: SensorCreate, db: Session = Depends(get_db)):
    return sensor_svr.create_sensor(db, data)


@router.delete("/{sensor_id}",  status_code=status.HTTP_204_NO_CONTENT)
def sensor_delete(sensor_id: int, db: Session = Depends(get_db)):
    return sensor_svr.delete_sensor(db, sensor_id)


@router.post("/prm", response_model=SensorPrmResponse)
def sensor_create_prm(data: SensorPrmCreate, db: Session = Depends(get_db)):
    return sensor_svr.create_sensor_prm(db, data)


@router.post("/prm/{sensor_id}", response_model=SensorPrmResponse)
def sensor_create_prm_id(sensor_id, data: SensorPrmCreateId, db: Session = Depends(get_db)):
    return sensor_svr.create_sensor_prm_id(db, sensor_id, data)


@router.patch("/{sensor_id}", response_model=SensorResponse)
def sensor_update(
    sensor_id: int, data: SensorUpdate, db: Session = Depends(get_db)
):
    return sensor_svr.update_sensor(db, sensor_id, data)
