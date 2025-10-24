from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    permissions_json: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    permissions_json: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[Any]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[Any]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget_amount: Optional[float]=None
    actual_cost: Optional[float]=None
    expected_leads: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadCampaigns(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget_amount: Optional[float]=None
    actual_cost: Optional[float]=None
    expected_leads: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    status_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    potential_revenue: Optional[float]=None
    priority: Optional[str]=None
    next_follow_up_at: Optional[Any]=None
    notes: Optional[str]=None
    is_qualified: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadLeads(BaseModel):
    status_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    potential_revenue: Optional[float]=None
    priority: Optional[str]=None
    next_follow_up_at: Optional[Any]=None
    notes: Optional[str]=None
    is_qualified: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    scheduled_at: Optional[Any]=None
    completed_at: Optional[Any]=None
    duration_minutes: Optional[int]=None
    summary: Optional[str]=None
    status: Optional[str]=None
    is_follow_up: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    scheduled_at: Optional[Any]=None
    completed_at: Optional[Any]=None
    duration_minutes: Optional[int]=None
    summary: Optional[str]=None
    status: Optional[str]=None
    is_follow_up: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadStatuses(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    display_order: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLeadStatuses(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    display_order: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadSources(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLeadSources(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostLeads(BaseModel):
    status_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    potential_revenue: Optional[Any]=None
    priority: Optional[str]=None
    next_follow_up_at: Optional[str]=None
    notes: Optional[str]=None
    is_qualified: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    budget_amount: Optional[Any]=None
    actual_cost: Optional[Any]=None
    expected_leads: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutLeadStatusesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    display_order: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadSourcesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    permissions_json: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    permissions_json: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    budget_amount: Optional[Any]=None
    actual_cost: Optional[Any]=None
    expected_leads: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    scheduled_at: Optional[str]=None
    completed_at: Optional[str]=None
    duration_minutes: Optional[int]=None
    summary: Optional[str]=None
    status: Optional[str]=None
    is_follow_up: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    status_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    title: Optional[str]=None
    potential_revenue: Optional[Any]=None
    priority: Optional[str]=None
    next_follow_up_at: Optional[str]=None
    notes: Optional[str]=None
    is_qualified: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    scheduled_at: Optional[str]=None
    completed_at: Optional[str]=None
    duration_minutes: Optional[int]=None
    summary: Optional[str]=None
    status: Optional[str]=None
    is_follow_up: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadStatuses(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    display_order: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadSources(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True

