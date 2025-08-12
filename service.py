from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_records_id(db: Session, id: int):

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))

    records_one = query.first()

    records_one = (
        (
            records_one.to_dict()
            if hasattr(records_one, "to_dict")
            else vars(records_one)
        )
        if records_one
        else records_one
    )

    res = {
        "records_one": records_one,
    }
    return res


async def post_records(db: Session, raw_data: schemas.PostRecords):
    person_name: str = raw_data.person_name
    person_details: str = raw_data.person_details
    activity_description: str = raw_data.activity_description
    activity_date: str = raw_data.activity_date
    activity_type: str = raw_data.activity_type

    record_to_be_added = {
        "person_name": person_name,
        "activity_date": activity_date,
        "activity_type": activity_type,
        "person_details": person_details,
        "activity_description": activity_description,
    }
    new_records = models.Records(**record_to_be_added)
    db.add(new_records)
    db.commit()
    db.refresh(new_records)
    records_inserted_record = new_records.to_dict()

    res = {
        "records_inserted_record": records_inserted_record,
    }
    return res


async def put_records_id(db: Session, raw_data: schemas.PutRecordsId):
    id: int = raw_data.id
    person_name: str = raw_data.person_name
    person_details: str = raw_data.person_details
    activity_description: str = raw_data.activity_description
    activity_date: str = raw_data.activity_date
    activity_type: str = raw_data.activity_type

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))
    records_edited_record = query.first()

    if records_edited_record:
        for key, value in {
            "id": id,
            "person_name": person_name,
            "activity_date": activity_date,
            "activity_type": activity_type,
            "person_details": person_details,
            "activity_description": activity_description,
        }.items():
            setattr(records_edited_record, key, value)

        db.commit()
        db.refresh(records_edited_record)

        records_edited_record = (
            records_edited_record.to_dict()
            if hasattr(records_edited_record, "to_dict")
            else vars(records_edited_record)
        )
    res = {
        "records_edited_record": records_edited_record,
    }
    return res


async def delete_records_id(db: Session, id: int):

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        records_deleted = record_to_delete.to_dict()
    else:
        records_deleted = record_to_delete
    res = {
        "records_deleted": records_deleted,
    }
    return res


async def get_records(db: Session):

    query = db.query(models.Records)

    records_all = query.all()
    records_all = (
        [new_data.to_dict() for new_data in records_all] if records_all else records_all
    )

    try:
        my_string = "Hello World"
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data_dict": {"records": records_all},
        "data_string": my_string,
        "data_integer": records_all[0]["id"],
        "data_list": records_all,
        "data_list": records_all,
    }
    return res
