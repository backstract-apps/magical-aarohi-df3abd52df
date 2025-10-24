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




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    permissions_json = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )


class Campaigns(Base):
    __tablename__ = 'campaigns'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    end_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    budget_amount = Column(Float, primary_key=False )
    actual_cost = Column(Float, primary_key=False )
    expected_leads = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )


class Leads(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True, autoincrement=True )
    status_id = Column(Integer, primary_key=False )
    source_id = Column(Integer, primary_key=False )
    campaign_id = Column(Integer, primary_key=False )
    assigned_user_id = Column(Integer, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    company = Column(String, primary_key=False )
    title = Column(String, primary_key=False )
    potential_revenue = Column(Float, primary_key=False )
    priority = Column(String, primary_key=False )
    next_follow_up_at = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    is_qualified = Column(Integer, primary_key=False )
    is_converted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )


class Activities(Base):
    __tablename__ = 'activities'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lead_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    activity_type = Column(String, primary_key=False )
    scheduled_at = Column(String, primary_key=False )
    completed_at = Column(String, primary_key=False )
    duration_minutes = Column(Integer, primary_key=False )
    summary = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_follow_up = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class LeadStatuses(Base):
    __tablename__ = 'lead_statuses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_final = Column(Integer, primary_key=False )
    display_order = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )


class LeadSources(Base):
    __tablename__ = 'lead_sources'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )


