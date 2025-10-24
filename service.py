from sqlalchemy.orm import Session, aliased
from database import SessionLocal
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


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    status_id: int = raw_data.status_id
    source_id: int = raw_data.source_id
    campaign_id: int = raw_data.campaign_id
    assigned_user_id: int = raw_data.assigned_user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    company: str = raw_data.company
    title: str = raw_data.title
    potential_revenue: float = raw_data.potential_revenue
    priority: str = raw_data.priority
    next_follow_up_at: str = raw_data.next_follow_up_at
    notes: str = raw_data.notes
    is_qualified: int = raw_data.is_qualified
    is_converted: int = raw_data.is_converted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "email": email,
        "notes": notes,
        "phone": phone,
        "title": title,
        "company": company,
        "priority": priority,
        "last_name": last_name,
        "source_id": source_id,
        "status_id": status_id,
        "created_at": created_at,
        "created_by": created_by,
        "first_name": first_name,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "campaign_id": campaign_id,
        "is_converted": is_converted,
        "is_qualified": is_qualified,
        "assigned_user_id": assigned_user_id,
        "next_follow_up_at": next_follow_up_at,
        "potential_revenue": potential_revenue,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    owner_user_id: int = raw_data.owner_user_id
    name: str = raw_data.name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    status: str = raw_data.status
    budget_amount: float = raw_data.budget_amount
    actual_cost: float = raw_data.actual_cost
    expected_leads: int = raw_data.expected_leads
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "name": name,
        "status": status,
        "end_date": end_date,
        "created_at": created_at,
        "created_by": created_by,
        "start_date": start_date,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "actual_cost": actual_cost,
        "description": description,
        "budget_amount": budget_amount,
        "owner_user_id": owner_user_id,
        "expected_leads": expected_leads,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_lead_sources_id(db: Session, id: int):

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))

    lead_sources_one = query.first()

    lead_sources_one = (
        (
            lead_sources_one.to_dict()
            if hasattr(lead_sources_one, "to_dict")
            else vars(lead_sources_one)
        )
        if lead_sources_one
        else lead_sources_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_one": lead_sources_one},
    }
    return res


async def put_lead_statuses_id(db: Session, raw_data: schemas.PutLeadStatusesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    display_order: int = raw_data.display_order
    created_at: str = raw_data.created_at

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))
    lead_statuses_edited_record = query.first()

    if lead_statuses_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_final": is_final,
            "created_at": created_at,
            "description": description,
            "display_order": display_order,
        }.items():
            setattr(lead_statuses_edited_record, key, value)

        db.commit()
        db.refresh(lead_statuses_edited_record)

        lead_statuses_edited_record = (
            lead_statuses_edited_record.to_dict()
            if hasattr(lead_statuses_edited_record, "to_dict")
            else vars(lead_statuses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_edited_record": lead_statuses_edited_record},
    }
    return res


async def put_lead_sources_id(db: Session, raw_data: schemas.PutLeadSourcesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))
    lead_sources_edited_record = query.first()

    if lead_sources_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_active": is_active,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(lead_sources_edited_record, key, value)

        db.commit()
        db.refresh(lead_sources_edited_record)

        lead_sources_edited_record = (
            lead_sources_edited_record.to_dict()
            if hasattr(lead_sources_edited_record, "to_dict")
            else vars(lead_sources_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_edited_record": lead_sources_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    avatar_url: str = raw_data.avatar_url
    last_login_at: str = raw_data.last_login_at
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "is_active": is_active,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "created_by": created_by,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "phone_number": phone_number,
        "last_login_at": last_login_at,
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


async def delete_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_statuses_deleted = record_to_delete.to_dict()
    else:
        lead_statuses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_deleted": lead_statuses_deleted},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    name: str = raw_data.name
    description: str = raw_data.description
    permissions_json: str = raw_data.permissions_json
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "permissions_json": permissions_json,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    permissions_json: str = raw_data.permissions_json
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "permissions_json": permissions_json,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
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


async def get_lead_sources(db: Session):

    query = db.query(models.LeadSources)

    lead_sources_all = query.all()
    lead_sources_all = (
        [new_data.to_dict() for new_data in lead_sources_all]
        if lead_sources_all
        else lead_sources_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_all": lead_sources_all},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    owner_user_id: int = raw_data.owner_user_id
    name: str = raw_data.name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    status: str = raw_data.status
    budget_amount: float = raw_data.budget_amount
    actual_cost: float = raw_data.actual_cost
    expected_leads: int = raw_data.expected_leads
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "end_date": end_date,
            "created_at": created_at,
            "created_by": created_by,
            "start_date": start_date,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "actual_cost": actual_cost,
            "description": description,
            "budget_amount": budget_amount,
            "owner_user_id": owner_user_id,
            "expected_leads": expected_leads,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    scheduled_at: str = raw_data.scheduled_at
    completed_at: str = raw_data.completed_at
    duration_minutes: int = raw_data.duration_minutes
    summary: str = raw_data.summary
    status: str = raw_data.status
    is_follow_up: int = raw_data.is_follow_up
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "lead_id": lead_id,
            "summary": summary,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "completed_at": completed_at,
            "is_follow_up": is_follow_up,
            "scheduled_at": scheduled_at,
            "activity_type": activity_type,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    status_id: int = raw_data.status_id
    source_id: int = raw_data.source_id
    campaign_id: int = raw_data.campaign_id
    assigned_user_id: int = raw_data.assigned_user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    company: str = raw_data.company
    title: str = raw_data.title
    potential_revenue: float = raw_data.potential_revenue
    priority: str = raw_data.priority
    next_follow_up_at: str = raw_data.next_follow_up_at
    notes: str = raw_data.notes
    is_qualified: int = raw_data.is_qualified
    is_converted: int = raw_data.is_converted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "notes": notes,
            "phone": phone,
            "title": title,
            "company": company,
            "priority": priority,
            "last_name": last_name,
            "source_id": source_id,
            "status_id": status_id,
            "created_at": created_at,
            "created_by": created_by,
            "first_name": first_name,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "campaign_id": campaign_id,
            "is_converted": is_converted,
            "is_qualified": is_qualified,
            "assigned_user_id": assigned_user_id,
            "next_follow_up_at": next_follow_up_at,
            "potential_revenue": potential_revenue,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def get_lead_statuses(db: Session):

    query = db.query(models.LeadStatuses)

    lead_statuses_all = query.all()
    lead_statuses_all = (
        [new_data.to_dict() for new_data in lead_statuses_all]
        if lead_statuses_all
        else lead_statuses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_all": lead_statuses_all},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    scheduled_at: str = raw_data.scheduled_at
    completed_at: str = raw_data.completed_at
    duration_minutes: int = raw_data.duration_minutes
    summary: str = raw_data.summary
    status: str = raw_data.status
    is_follow_up: int = raw_data.is_follow_up
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "lead_id": lead_id,
        "summary": summary,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "completed_at": completed_at,
        "is_follow_up": is_follow_up,
        "scheduled_at": scheduled_at,
        "activity_type": activity_type,
        "duration_minutes": duration_minutes,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def delete_lead_sources_id(db: Session, id: int):

    query = db.query(models.LeadSources)
    query = query.filter(and_(models.LeadSources.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_sources_deleted = record_to_delete.to_dict()
    else:
        lead_sources_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_deleted": lead_sources_deleted},
    }
    return res


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def get_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    lead_statuses_one = query.first()

    lead_statuses_one = (
        (
            lead_statuses_one.to_dict()
            if hasattr(lead_statuses_one, "to_dict")
            else vars(lead_statuses_one)
        )
        if lead_statuses_one
        else lead_statuses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_one": lead_statuses_one},
    }
    return res


async def post_lead_statuses(db: Session, raw_data: schemas.PostLeadStatuses):
    name: str = raw_data.name
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    display_order: int = raw_data.display_order
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "is_final": is_final,
        "created_at": created_at,
        "description": description,
        "display_order": display_order,
    }
    new_lead_statuses = models.LeadStatuses(**record_to_be_added)
    db.add(new_lead_statuses)
    db.commit()
    db.refresh(new_lead_statuses)
    lead_statuses_inserted_record = new_lead_statuses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_inserted_record": lead_statuses_inserted_record},
    }
    return res


async def post_lead_sources(db: Session, raw_data: schemas.PostLeadSources):
    name: str = raw_data.name
    description: str = raw_data.description
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "is_active": is_active,
        "created_at": created_at,
        "description": description,
    }
    new_lead_sources = models.LeadSources(**record_to_be_added)
    db.add(new_lead_sources)
    db.commit()
    db.refresh(new_lead_sources)
    lead_sources_inserted_record = new_lead_sources.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_sources_inserted_record": lead_sources_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    avatar_url: str = raw_data.avatar_url
    last_login_at: str = raw_data.last_login_at
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "is_active": is_active,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "created_by": created_by,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "phone_number": phone_number,
            "last_login_at": last_login_at,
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
