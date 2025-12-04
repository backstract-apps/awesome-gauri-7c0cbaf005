from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res


async def post_audit_logs(db: Session, raw_data: schemas.PostAuditLogs):
    user_id: int = raw_data.user_id
    action_type: str = raw_data.action_type
    resource_id: int = raw_data.resource_id
    details: str = raw_data.details
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "details": details,
        "user_id": user_id,
        "created_at": created_at,
        "action_type": action_type,
        "resource_id": resource_id,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def get_analysis_results_id(db: Session, id: int):

    query = db.query(models.AnalysisResults)
    query = query.filter(and_(models.AnalysisResults.id == id))

    analysis_results_one = query.first()

    analysis_results_one = (
        (
            analysis_results_one.to_dict()
            if hasattr(analysis_results_one, "to_dict")
            else vars(analysis_results_one)
        )
        if analysis_results_one
        else analysis_results_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_results_one": analysis_results_one},
    }
    return res


async def post_analysis_results(db: Session, raw_data: schemas.PostAnalysisResults):
    image_set_id: int = raw_data.image_set_id
    calibration_id: int = raw_data.calibration_id
    hpht_count: int = raw_data.hpht_count
    cvd_count: int = raw_data.cvd_count
    confidence_score: float = raw_data.confidence_score
    output_image_path: str = raw_data.output_image_path
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "cvd_count": cvd_count,
        "created_at": created_at,
        "hpht_count": hpht_count,
        "image_set_id": image_set_id,
        "calibration_id": calibration_id,
        "confidence_score": confidence_score,
        "output_image_path": output_image_path,
    }
    new_analysis_results = models.AnalysisResults(**record_to_be_added)
    db.add(new_analysis_results)
    db.commit()
    db.refresh(new_analysis_results)
    analysis_results_inserted_record = new_analysis_results.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_results_inserted_record": analysis_results_inserted_record},
    }
    return res


async def put_analysis_results_id(db: Session, raw_data: schemas.PutAnalysisResultsId):
    id: int = raw_data.id
    image_set_id: int = raw_data.image_set_id
    calibration_id: int = raw_data.calibration_id
    hpht_count: int = raw_data.hpht_count
    cvd_count: int = raw_data.cvd_count
    confidence_score: float = raw_data.confidence_score
    output_image_path: str = raw_data.output_image_path
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AnalysisResults)
    query = query.filter(and_(models.AnalysisResults.id == id))
    analysis_results_edited_record = query.first()

    if analysis_results_edited_record:
        for key, value in {
            "id": id,
            "cvd_count": cvd_count,
            "created_at": created_at,
            "hpht_count": hpht_count,
            "image_set_id": image_set_id,
            "calibration_id": calibration_id,
            "confidence_score": confidence_score,
            "output_image_path": output_image_path,
        }.items():
            setattr(analysis_results_edited_record, key, value)

        db.commit()
        db.refresh(analysis_results_edited_record)

        analysis_results_edited_record = (
            analysis_results_edited_record.to_dict()
            if hasattr(analysis_results_edited_record, "to_dict")
            else vars(analysis_results_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_results_edited_record": analysis_results_edited_record},
    }
    return res


async def get_image_sets_id(db: Session, id: int):

    query = db.query(models.ImageSets)
    query = query.filter(and_(models.ImageSets.id == id))

    image_sets_one = query.first()

    image_sets_one = (
        (
            image_sets_one.to_dict()
            if hasattr(image_sets_one, "to_dict")
            else vars(image_sets_one)
        )
        if image_sets_one
        else image_sets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_sets_one": image_sets_one},
    }
    return res


async def post_image_sets(db: Session, raw_data: schemas.PostImageSets):
    user_id: int = raw_data.user_id
    material_id: str = raw_data.material_id
    whitelight_image_path: str = raw_data.whitelight_image_path
    high_gain_image_path: str = raw_data.high_gain_image_path
    long_phos_image_path: str = raw_data.long_phos_image_path
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "material_id": material_id,
        "high_gain_image_path": high_gain_image_path,
        "long_phos_image_path": long_phos_image_path,
        "whitelight_image_path": whitelight_image_path,
    }
    new_image_sets = models.ImageSets(**record_to_be_added)
    db.add(new_image_sets)
    db.commit()
    db.refresh(new_image_sets)
    image_sets_inserted_record = new_image_sets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_sets_inserted_record": image_sets_inserted_record},
    }
    return res


async def put_image_sets_id(db: Session, raw_data: schemas.PutImageSetsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    material_id: str = raw_data.material_id
    whitelight_image_path: str = raw_data.whitelight_image_path
    high_gain_image_path: str = raw_data.high_gain_image_path
    long_phos_image_path: str = raw_data.long_phos_image_path
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ImageSets)
    query = query.filter(and_(models.ImageSets.id == id))
    image_sets_edited_record = query.first()

    if image_sets_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "material_id": material_id,
            "high_gain_image_path": high_gain_image_path,
            "long_phos_image_path": long_phos_image_path,
            "whitelight_image_path": whitelight_image_path,
        }.items():
            setattr(image_sets_edited_record, key, value)

        db.commit()
        db.refresh(image_sets_edited_record)

        image_sets_edited_record = (
            image_sets_edited_record.to_dict()
            if hasattr(image_sets_edited_record, "to_dict")
            else vars(image_sets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_sets_edited_record": image_sets_edited_record},
    }
    return res


async def delete_image_sets_id(db: Session, id: int):

    query = db.query(models.ImageSets)
    query = query.filter(and_(models.ImageSets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        image_sets_deleted = record_to_delete.to_dict()
    else:
        image_sets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_sets_deleted": image_sets_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_analysis_results_id(db: Session, id: int):

    query = db.query(models.AnalysisResults)
    query = query.filter(and_(models.AnalysisResults.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analysis_results_deleted = record_to_delete.to_dict()
    else:
        analysis_results_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_results_deleted": analysis_results_deleted},
    }
    return res


async def post_calibration_settings(
    db: Session, raw_data: schemas.PostCalibrationSettings
):
    name: str = raw_data.name
    visibility_threshold_lp: float = raw_data.visibility_threshold_lp
    visibility_threshold_hg: float = raw_data.visibility_threshold_hg
    cvd_exclusion_color_range_hsv: str = raw_data.cvd_exclusion_color_range_hsv
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "is_default": is_default,
        "visibility_threshold_hg": visibility_threshold_hg,
        "visibility_threshold_lp": visibility_threshold_lp,
        "cvd_exclusion_color_range_hsv": cvd_exclusion_color_range_hsv,
    }
    new_calibration_settings = models.CalibrationSettings(**record_to_be_added)
    db.add(new_calibration_settings)
    db.commit()
    db.refresh(new_calibration_settings)
    calibration_settings_inserted_record = new_calibration_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "calibration_settings_inserted_record": calibration_settings_inserted_record
        },
    }
    return res


async def put_calibration_settings_id(
    db: Session, raw_data: schemas.PutCalibrationSettingsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    visibility_threshold_lp: float = raw_data.visibility_threshold_lp
    visibility_threshold_hg: float = raw_data.visibility_threshold_hg
    cvd_exclusion_color_range_hsv: str = raw_data.cvd_exclusion_color_range_hsv
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.CalibrationSettings)
    query = query.filter(and_(models.CalibrationSettings.id == id))
    calibration_settings_edited_record = query.first()

    if calibration_settings_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "is_default": is_default,
            "visibility_threshold_hg": visibility_threshold_hg,
            "visibility_threshold_lp": visibility_threshold_lp,
            "cvd_exclusion_color_range_hsv": cvd_exclusion_color_range_hsv,
        }.items():
            setattr(calibration_settings_edited_record, key, value)

        db.commit()
        db.refresh(calibration_settings_edited_record)

        calibration_settings_edited_record = (
            calibration_settings_edited_record.to_dict()
            if hasattr(calibration_settings_edited_record, "to_dict")
            else vars(calibration_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "calibration_settings_edited_record": calibration_settings_edited_record
        },
    }
    return res


async def get_calibration_settings(db: Session):

    query = db.query(models.CalibrationSettings)

    calibration_settings_all = query.all()
    calibration_settings_all = (
        [new_data.to_dict() for new_data in calibration_settings_all]
        if calibration_settings_all
        else calibration_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_settings_all": calibration_settings_all},
    }
    return res


async def get_image_sets(db: Session):

    query = db.query(models.ImageSets)

    image_sets_all = query.all()
    image_sets_all = (
        [new_data.to_dict() for new_data in image_sets_all]
        if image_sets_all
        else image_sets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"image_sets_all": image_sets_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_calibration_settings_id(db: Session, id: int):

    query = db.query(models.CalibrationSettings)
    query = query.filter(and_(models.CalibrationSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        calibration_settings_deleted = record_to_delete.to_dict()
    else:
        calibration_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_settings_deleted": calibration_settings_deleted},
    }
    return res


async def get_analysis_results(db: Session):

    query = db.query(models.AnalysisResults)

    analysis_results_all = query.all()
    analysis_results_all = (
        [new_data.to_dict() for new_data in analysis_results_all]
        if analysis_results_all
        else analysis_results_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_results_all": analysis_results_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_audit_logs(db: Session):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def get_calibration_settings_id(db: Session, id: int):

    query = db.query(models.CalibrationSettings)
    query = query.filter(and_(models.CalibrationSettings.id == id))

    calibration_settings_one = query.first()

    calibration_settings_one = (
        (
            calibration_settings_one.to_dict()
            if hasattr(calibration_settings_one, "to_dict")
            else vars(calibration_settings_one)
        )
        if calibration_settings_one
        else calibration_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_settings_one": calibration_settings_one},
    }
    return res


async def put_audit_logs_id(db: Session, raw_data: schemas.PutAuditLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    action_type: str = raw_data.action_type
    resource_id: int = raw_data.resource_id
    details: str = raw_data.details
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "details": details,
            "user_id": user_id,
            "created_at": created_at,
            "action_type": action_type,
            "resource_id": resource_id,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()
        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res
