from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Records(BaseModel):
    person_name: Optional[str]=None
    person_details: Optional[str]=None
    activity_description: Optional[str]=None
    activity_date: Optional[Any]=None
    activity_type: Optional[str]=None


class ReadRecords(BaseModel):
    person_name: Optional[str]=None
    person_details: Optional[str]=None
    activity_description: Optional[str]=None
    activity_date: Optional[Any]=None
    activity_type: Optional[str]=None
    class Config:
        from_attributes = True




class PostRecords(BaseModel):
    person_name: Optional[str]=None
    person_details: Optional[str]=None
    activity_description: Optional[str]=None
    activity_date: Optional[str]=None
    activity_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecordsId(BaseModel):
    id: Optional[int]=None
    person_name: Optional[str]=None
    person_details: Optional[str]=None
    activity_description: Optional[str]=None
    activity_date: Optional[str]=None
    activity_type: Optional[str]=None

    class Config:
        from_attributes = True

