from pydantic import BaseModel, ConfigDict

class SensorBase(BaseModel):
    sensor_number: int 
    name: str

class SensorCreate(SensorBase):
    pass


class SensorUpdate(SensorBase):
    pass

class Sensor_list(SensorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int

class SensorResponse(SensorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    

class SensorPrmBase(BaseModel):
    tag: str
    name: str
    unit: str


class SensorPrmCreate(SensorPrmBase):
    sensor_id: int
    

class SensorPrmCreateId(SensorPrmBase):
    pass
    

class SensorPrmResponse(SensorPrmBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    sensor_id: int
   

