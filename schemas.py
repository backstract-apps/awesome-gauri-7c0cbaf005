from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class CalibrationSettings(BaseModel):
    name: Optional[str]=None
    visibility_threshold_lp: Optional[float]=None
    visibility_threshold_hg: Optional[float]=None
    cvd_exclusion_color_range_hsv: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadCalibrationSettings(BaseModel):
    name: Optional[str]=None
    visibility_threshold_lp: Optional[float]=None
    visibility_threshold_hg: Optional[float]=None
    cvd_exclusion_color_range_hsv: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ImageSets(BaseModel):
    user_id: Optional[int]=None
    material_id: Optional[str]=None
    whitelight_image_path: Optional[str]=None
    high_gain_image_path: Optional[str]=None
    long_phos_image_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadImageSets(BaseModel):
    user_id: Optional[int]=None
    material_id: Optional[str]=None
    whitelight_image_path: Optional[str]=None
    high_gain_image_path: Optional[str]=None
    long_phos_image_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AnalysisResults(BaseModel):
    image_set_id: Optional[int]=None
    calibration_id: Optional[int]=None
    hpht_count: Optional[int]=None
    cvd_count: Optional[int]=None
    confidence_score: Optional[float]=None
    output_image_path: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAnalysisResults(BaseModel):
    image_set_id: Optional[int]=None
    calibration_id: Optional[int]=None
    hpht_count: Optional[int]=None
    cvd_count: Optional[int]=None
    confidence_score: Optional[float]=None
    output_image_path: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    resource_id: Optional[int]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    resource_id: Optional[int]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    resource_id: Optional[int]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalysisResults(BaseModel):
    image_set_id: Optional[int]=None
    calibration_id: Optional[int]=None
    hpht_count: Optional[int]=None
    cvd_count: Optional[int]=None
    confidence_score: Optional[Any]=None
    output_image_path: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalysisResultsId(BaseModel):
    id: int = Field(...)
    image_set_id: Optional[int]=None
    calibration_id: Optional[int]=None
    hpht_count: Optional[int]=None
    cvd_count: Optional[int]=None
    confidence_score: Optional[Any]=None
    output_image_path: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostImageSets(BaseModel):
    user_id: Optional[int]=None
    material_id: Optional[str]=None
    whitelight_image_path: Optional[str]=None
    high_gain_image_path: Optional[str]=None
    long_phos_image_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutImageSetsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    material_id: Optional[str]=None
    whitelight_image_path: Optional[str]=None
    high_gain_image_path: Optional[str]=None
    long_phos_image_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCalibrationSettings(BaseModel):
    name: Optional[str]=None
    visibility_threshold_lp: Optional[Any]=None
    visibility_threshold_hg: Optional[Any]=None
    cvd_exclusion_color_range_hsv: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCalibrationSettingsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    visibility_threshold_lp: Optional[Any]=None
    visibility_threshold_hg: Optional[Any]=None
    cvd_exclusion_color_range_hsv: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    resource_id: Optional[int]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnalysisResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_analysis_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetImageSetsIdQueryParams(BaseModel):
    """Query parameter validation for get_image_sets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteImageSetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_image_sets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalysisResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analysis_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCalibrationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_calibration_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCalibrationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_calibration_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
