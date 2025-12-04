from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class CalibrationSettings(Base):
    __tablename__ = 'calibration_settings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    visibility_threshold_lp = Column(Float, primary_key=False )
    visibility_threshold_hg = Column(Float, primary_key=False )
    cvd_exclusion_color_range_hsv = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ImageSets(Base):
    __tablename__ = 'image_sets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    material_id = Column(String, primary_key=False )
    whitelight_image_path = Column(String, primary_key=False )
    high_gain_image_path = Column(String, primary_key=False )
    long_phos_image_path = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AnalysisResults(Base):
    __tablename__ = 'analysis_results'
    id = Column(Integer, primary_key=True, autoincrement=True )
    image_set_id = Column(Integer, primary_key=False )
    calibration_id = Column(Integer, primary_key=False )
    hpht_count = Column(Integer, primary_key=False )
    cvd_count = Column(Integer, primary_key=False )
    confidence_score = Column(Float, primary_key=False )
    output_image_path = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AuditLogs(Base):
    __tablename__ = 'audit_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    action_type = Column(String, primary_key=False )
    resource_id = Column(Integer, primary_key=False )
    details = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


