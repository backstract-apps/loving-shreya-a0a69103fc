from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_daily_top_picks(request: Request, db: Session):

    query = db.query(models.DailyTopPicks)

    daily_top_picks_all = query.all()
    daily_top_picks_all = (
        [new_data.to_dict() for new_data in daily_top_picks_all]
        if daily_top_picks_all
        else daily_top_picks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_top_picks_all": daily_top_picks_all},
    }
    return res


async def get_daily_top_picks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DailyTopPicks)
    query = query.filter(and_(models.DailyTopPicks.id == id))

    daily_top_picks_one = query.first()

    daily_top_picks_one = (
        (
            daily_top_picks_one.to_dict()
            if hasattr(daily_top_picks_one, "to_dict")
            else vars(daily_top_picks_one)
        )
        if daily_top_picks_one
        else daily_top_picks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_top_picks_one": daily_top_picks_one},
    }
    return res


async def post_daily_top_picks(
    request: Request,
    db: Session,
    raw_data: schemas.PostDailyTopPicks,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    picked_user_id: Union[int, float] = raw_data.picked_user_id
    pick_date: str = convert_to_datetime(raw_data.pick_date)
    compatibility_score: float = raw_data.compatibility_score
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "pick_date": pick_date,
        "created_at": created_at,
        "picked_user_id": picked_user_id,
        "compatibility_score": compatibility_score,
    }
    new_daily_top_picks = models.DailyTopPicks(**record_to_be_added)
    db.add(new_daily_top_picks)
    db.commit()
    db.refresh(new_daily_top_picks)
    daily_top_picks_inserted_record = new_daily_top_picks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_top_picks_inserted_record": daily_top_picks_inserted_record},
    }
    return res


async def get_match_preferences(request: Request, db: Session):

    query = db.query(models.MatchPreferences)

    match_preferences_all = query.all()
    match_preferences_all = (
        [new_data.to_dict() for new_data in match_preferences_all]
        if match_preferences_all
        else match_preferences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"match_preferences_all": match_preferences_all},
    }
    return res


async def get_match_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MatchPreferences)
    query = query.filter(and_(models.MatchPreferences.id == id))

    match_preferences_one = query.first()

    match_preferences_one = (
        (
            match_preferences_one.to_dict()
            if hasattr(match_preferences_one, "to_dict")
            else vars(match_preferences_one)
        )
        if match_preferences_one
        else match_preferences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"match_preferences_one": match_preferences_one},
    }
    return res


async def post_match_preferences(
    request: Request,
    db: Session,
    raw_data: schemas.PostMatchPreferences,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    min_age: Union[int, float] = raw_data.min_age
    max_age: Union[int, float] = raw_data.max_age
    max_distance_km: Union[int, float] = raw_data.max_distance_km
    preferred_gender: str = raw_data.preferred_gender
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "max_age": max_age,
        "min_age": min_age,
        "user_id": user_id,
        "updated_at": updated_at,
        "max_distance_km": max_distance_km,
        "preferred_gender": preferred_gender,
    }
    new_match_preferences = models.MatchPreferences(**record_to_be_added)
    db.add(new_match_preferences)
    db.commit()
    db.refresh(new_match_preferences)
    match_preferences_inserted_record = new_match_preferences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "match_preferences_inserted_record": match_preferences_inserted_record
        },
    }
    return res


async def get_subscriptions(request: Request, db: Session):

    query = db.query(models.Subscriptions)

    subscriptions_all = query.all()
    subscriptions_all = (
        [new_data.to_dict() for new_data in subscriptions_all]
        if subscriptions_all
        else subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_all": subscriptions_all},
    }
    return res


async def get_subscriptions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    subscriptions_one = query.first()

    subscriptions_one = (
        (
            subscriptions_one.to_dict()
            if hasattr(subscriptions_one, "to_dict")
            else vars(subscriptions_one)
        )
        if subscriptions_one
        else subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_one": subscriptions_one},
    }
    return res


async def post_subscriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubscriptions,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_type: str = raw_data.plan_type
    status: str = raw_data.status
    started_at: str = convert_to_datetime(raw_data.started_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    payment_reference: str = raw_data.payment_reference
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "status": status,
        "user_id": user_id,
        "plan_type": plan_type,
        "created_at": created_at,
        "expires_at": expires_at,
        "started_at": started_at,
        "payment_reference": payment_reference,
    }
    new_subscriptions = models.Subscriptions(**record_to_be_added)
    db.add(new_subscriptions)
    db.commit()
    db.refresh(new_subscriptions)
    subscriptions_inserted_record = new_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_inserted_record": subscriptions_inserted_record},
    }
    return res


async def get_interest_tags(request: Request, db: Session):

    query = db.query(models.InterestTags)

    interest_tags_all = query.all()
    interest_tags_all = (
        [new_data.to_dict() for new_data in interest_tags_all]
        if interest_tags_all
        else interest_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interest_tags_all": interest_tags_all},
    }
    return res


async def get_interest_tags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.InterestTags)
    query = query.filter(and_(models.InterestTags.id == id))

    interest_tags_one = query.first()

    interest_tags_one = (
        (
            interest_tags_one.to_dict()
            if hasattr(interest_tags_one, "to_dict")
            else vars(interest_tags_one)
        )
        if interest_tags_one
        else interest_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interest_tags_one": interest_tags_one},
    }
    return res


async def get_profile_prompt_responses(request: Request, db: Session):

    query = db.query(models.ProfilePromptResponses)

    profile_prompt_responses_all = query.all()
    profile_prompt_responses_all = (
        [new_data.to_dict() for new_data in profile_prompt_responses_all]
        if profile_prompt_responses_all
        else profile_prompt_responses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_prompt_responses_all": profile_prompt_responses_all},
    }
    return res


async def get_profile_prompt_responses_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfilePromptResponses)
    query = query.filter(and_(models.ProfilePromptResponses.id == id))

    profile_prompt_responses_one = query.first()

    profile_prompt_responses_one = (
        (
            profile_prompt_responses_one.to_dict()
            if hasattr(profile_prompt_responses_one, "to_dict")
            else vars(profile_prompt_responses_one)
        )
        if profile_prompt_responses_one
        else profile_prompt_responses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_prompt_responses_one": profile_prompt_responses_one},
    }
    return res


async def post_profile_prompt_responses(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfilePromptResponses,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    prompt_id: Union[int, float] = raw_data.prompt_id
    answer: str = raw_data.answer
    display_order: Union[int, float] = raw_data.display_order
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "answer": answer,
        "prompt_id": prompt_id,
        "created_at": created_at,
        "profile_id": profile_id,
        "display_order": display_order,
    }
    new_profile_prompt_responses = models.ProfilePromptResponses(**record_to_be_added)
    db.add(new_profile_prompt_responses)
    db.commit()
    db.refresh(new_profile_prompt_responses)
    profile_prompt_responses_inserted_record = new_profile_prompt_responses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "profile_prompt_responses_inserted_record": profile_prompt_responses_inserted_record
        },
    }
    return res


async def get_user_reports(request: Request, db: Session):

    query = db.query(models.UserReports)

    user_reports_all = query.all()
    user_reports_all = (
        [new_data.to_dict() for new_data in user_reports_all]
        if user_reports_all
        else user_reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reports_all": user_reports_all},
    }
    return res


async def get_user_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserReports)
    query = query.filter(and_(models.UserReports.id == id))

    user_reports_one = query.first()

    user_reports_one = (
        (
            user_reports_one.to_dict()
            if hasattr(user_reports_one, "to_dict")
            else vars(user_reports_one)
        )
        if user_reports_one
        else user_reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reports_one": user_reports_one},
    }
    return res


async def post_user_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserReports,
):
    id: Union[int, float] = raw_data.id
    reporter_id: Union[int, float] = raw_data.reporter_id
    reported_id: Union[int, float] = raw_data.reported_id
    reason: str = raw_data.reason
    details: str = raw_data.details
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "reason": reason,
        "status": status,
        "details": details,
        "created_at": created_at,
        "reported_id": reported_id,
        "reporter_id": reporter_id,
    }
    new_user_reports = models.UserReports(**record_to_be_added)
    db.add(new_user_reports)
    db.commit()
    db.refresh(new_user_reports)
    user_reports_inserted_record = new_user_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reports_inserted_record": user_reports_inserted_record},
    }
    return res


async def put_user_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserReportsId,
):
    id: Union[int, float] = raw_data.id
    reporter_id: Union[int, float] = raw_data.reporter_id
    reported_id: Union[int, float] = raw_data.reported_id
    reason: str = raw_data.reason
    details: str = raw_data.details
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserReports)
    query = query.filter(and_(models.UserReports.id == id))
    user_reports_edited_record = query.first()

    if user_reports_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "status": status,
            "details": details,
            "created_at": created_at,
            "reported_id": reported_id,
            "reporter_id": reporter_id,
        }.items():
            setattr(user_reports_edited_record, key, value)

        db.commit()

        db.refresh(user_reports_edited_record)

        user_reports_edited_record = (
            user_reports_edited_record.to_dict()
            if hasattr(user_reports_edited_record, "to_dict")
            else vars(user_reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reports_edited_record": user_reports_edited_record},
    }
    return res


async def delete_user_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserReports)
    query = query.filter(and_(models.UserReports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_reports_deleted = record_to_delete.to_dict()
    else:
        user_reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_reports_deleted": user_reports_deleted},
    }
    return res


async def get_like_visibility_log(request: Request, db: Session):

    query = db.query(models.LikeVisibilityLog)

    like_visibility_log_all = query.all()
    like_visibility_log_all = (
        [new_data.to_dict() for new_data in like_visibility_log_all]
        if like_visibility_log_all
        else like_visibility_log_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"like_visibility_log_all": like_visibility_log_all},
    }
    return res


async def get_like_visibility_log_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LikeVisibilityLog)
    query = query.filter(and_(models.LikeVisibilityLog.id == id))

    like_visibility_log_one = query.first()

    like_visibility_log_one = (
        (
            like_visibility_log_one.to_dict()
            if hasattr(like_visibility_log_one, "to_dict")
            else vars(like_visibility_log_one)
        )
        if like_visibility_log_one
        else like_visibility_log_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"like_visibility_log_one": like_visibility_log_one},
    }
    return res


async def post_like_visibility_log(
    request: Request,
    db: Session,
    raw_data: schemas.PostLikeVisibilityLog,
):
    id: Union[int, float] = raw_data.id
    liked_user_id: Union[int, float] = raw_data.liked_user_id
    liker_user_id: Union[int, float] = raw_data.liker_user_id
    swipe_id: Union[int, float] = raw_data.swipe_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "swipe_id": swipe_id,
        "created_at": created_at,
        "liked_user_id": liked_user_id,
        "liker_user_id": liker_user_id,
    }
    new_like_visibility_log = models.LikeVisibilityLog(**record_to_be_added)
    db.add(new_like_visibility_log)
    db.commit()
    db.refresh(new_like_visibility_log)
    like_visibility_log_inserted_record = new_like_visibility_log.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "like_visibility_log_inserted_record": like_visibility_log_inserted_record
        },
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    date_of_birth: str = raw_data.date_of_birth
    gender: str = raw_data.gender
    sexual_orientation: str = raw_data.sexual_orientation
    bio: str = raw_data.bio
    relationship_intent: str = raw_data.relationship_intent
    height: Union[int, float] = raw_data.height
    education: str = raw_data.education
    job_title: str = raw_data.job_title
    location_city: str = raw_data.location_city
    location_lat: float = raw_data.location_lat
    location_lng: float = raw_data.location_lng
    is_verified: Union[int, float] = raw_data.is_verified
    visibility_status: str = raw_data.visibility_status
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "bio": bio,
        "gender": gender,
        "height": height,
        "user_id": user_id,
        "education": education,
        "job_title": job_title,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "display_name": display_name,
        "location_lat": location_lat,
        "location_lng": location_lng,
        "date_of_birth": date_of_birth,
        "location_city": location_city,
        "visibility_status": visibility_status,
        "sexual_orientation": sexual_orientation,
        "relationship_intent": relationship_intent,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    date_of_birth: str = raw_data.date_of_birth
    gender: str = raw_data.gender
    sexual_orientation: str = raw_data.sexual_orientation
    bio: str = raw_data.bio
    relationship_intent: str = raw_data.relationship_intent
    height: Union[int, float] = raw_data.height
    education: str = raw_data.education
    job_title: str = raw_data.job_title
    location_city: str = raw_data.location_city
    location_lat: float = raw_data.location_lat
    location_lng: float = raw_data.location_lng
    is_verified: Union[int, float] = raw_data.is_verified
    visibility_status: str = raw_data.visibility_status
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "gender": gender,
            "height": height,
            "user_id": user_id,
            "education": education,
            "job_title": job_title,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "display_name": display_name,
            "location_lat": location_lat,
            "location_lng": location_lng,
            "date_of_birth": date_of_birth,
            "location_city": location_city,
            "visibility_status": visibility_status,
            "sexual_orientation": sexual_orientation,
            "relationship_intent": relationship_intent,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_boost_credits(request: Request, db: Session):

    query = db.query(models.BoostCredits)

    boost_credits_all = query.all()
    boost_credits_all = (
        [new_data.to_dict() for new_data in boost_credits_all]
        if boost_credits_all
        else boost_credits_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boost_credits_all": boost_credits_all},
    }
    return res


async def get_boost_credits_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BoostCredits)
    query = query.filter(and_(models.BoostCredits.id == id))

    boost_credits_one = query.first()

    boost_credits_one = (
        (
            boost_credits_one.to_dict()
            if hasattr(boost_credits_one, "to_dict")
            else vars(boost_credits_one)
        )
        if boost_credits_one
        else boost_credits_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boost_credits_one": boost_credits_one},
    }
    return res


async def post_boost_credits(
    request: Request,
    db: Session,
    raw_data: schemas.PostBoostCredits,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    credits_remaining: Union[int, float] = raw_data.credits_remaining
    last_updated_at: str = convert_to_datetime(raw_data.last_updated_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "last_updated_at": last_updated_at,
        "credits_remaining": credits_remaining,
    }
    new_boost_credits = models.BoostCredits(**record_to_be_added)
    db.add(new_boost_credits)
    db.commit()
    db.refresh(new_boost_credits)
    boost_credits_inserted_record = new_boost_credits.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boost_credits_inserted_record": boost_credits_inserted_record},
    }
    return res


async def put_match_preferences_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMatchPreferencesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    min_age: Union[int, float] = raw_data.min_age
    max_age: Union[int, float] = raw_data.max_age
    max_distance_km: Union[int, float] = raw_data.max_distance_km
    preferred_gender: str = raw_data.preferred_gender
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.MatchPreferences)
    query = query.filter(and_(models.MatchPreferences.id == id))
    match_preferences_edited_record = query.first()

    if match_preferences_edited_record:
        for key, value in {
            "id": id,
            "max_age": max_age,
            "min_age": min_age,
            "user_id": user_id,
            "updated_at": updated_at,
            "max_distance_km": max_distance_km,
            "preferred_gender": preferred_gender,
        }.items():
            setattr(match_preferences_edited_record, key, value)

        db.commit()

        db.refresh(match_preferences_edited_record)

        match_preferences_edited_record = (
            match_preferences_edited_record.to_dict()
            if hasattr(match_preferences_edited_record, "to_dict")
            else vars(match_preferences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"match_preferences_edited_record": match_preferences_edited_record},
    }
    return res


async def delete_match_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MatchPreferences)
    query = query.filter(and_(models.MatchPreferences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        match_preferences_deleted = record_to_delete.to_dict()
    else:
        match_preferences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"match_preferences_deleted": match_preferences_deleted},
    }
    return res


async def get_notification_preferences(request: Request, db: Session):

    query = db.query(models.NotificationPreferences)

    notification_preferences_all = query.all()
    notification_preferences_all = (
        [new_data.to_dict() for new_data in notification_preferences_all]
        if notification_preferences_all
        else notification_preferences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_all": notification_preferences_all},
    }
    return res


async def get_notification_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))

    notification_preferences_one = query.first()

    notification_preferences_one = (
        (
            notification_preferences_one.to_dict()
            if hasattr(notification_preferences_one, "to_dict")
            else vars(notification_preferences_one)
        )
        if notification_preferences_one
        else notification_preferences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_one": notification_preferences_one},
    }
    return res


async def put_daily_top_picks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDailyTopPicksId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    picked_user_id: Union[int, float] = raw_data.picked_user_id
    pick_date: str = convert_to_datetime(raw_data.pick_date)
    compatibility_score: float = raw_data.compatibility_score
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.DailyTopPicks)
    query = query.filter(and_(models.DailyTopPicks.id == id))
    daily_top_picks_edited_record = query.first()

    if daily_top_picks_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "pick_date": pick_date,
            "created_at": created_at,
            "picked_user_id": picked_user_id,
            "compatibility_score": compatibility_score,
        }.items():
            setattr(daily_top_picks_edited_record, key, value)

        db.commit()

        db.refresh(daily_top_picks_edited_record)

        daily_top_picks_edited_record = (
            daily_top_picks_edited_record.to_dict()
            if hasattr(daily_top_picks_edited_record, "to_dict")
            else vars(daily_top_picks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_top_picks_edited_record": daily_top_picks_edited_record},
    }
    return res


async def delete_daily_top_picks_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.DailyTopPicks)
    query = query.filter(and_(models.DailyTopPicks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_top_picks_deleted = record_to_delete.to_dict()
    else:
        daily_top_picks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_top_picks_deleted": daily_top_picks_deleted},
    }
    return res


async def get_profile_boosts(request: Request, db: Session):

    query = db.query(models.ProfileBoosts)

    profile_boosts_all = query.all()
    profile_boosts_all = (
        [new_data.to_dict() for new_data in profile_boosts_all]
        if profile_boosts_all
        else profile_boosts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_boosts_all": profile_boosts_all},
    }
    return res


async def get_profile_boosts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProfileBoosts)
    query = query.filter(and_(models.ProfileBoosts.id == id))

    profile_boosts_one = query.first()

    profile_boosts_one = (
        (
            profile_boosts_one.to_dict()
            if hasattr(profile_boosts_one, "to_dict")
            else vars(profile_boosts_one)
        )
        if profile_boosts_one
        else profile_boosts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_boosts_one": profile_boosts_one},
    }
    return res


async def get_swipes(request: Request, db: Session):

    query = db.query(models.Swipes)

    swipes_all = query.all()
    swipes_all = (
        [new_data.to_dict() for new_data in swipes_all] if swipes_all else swipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"swipes_all": swipes_all},
    }
    return res


async def get_swipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Swipes)
    query = query.filter(and_(models.Swipes.id == id))

    swipes_one = query.first()

    swipes_one = (
        (swipes_one.to_dict() if hasattr(swipes_one, "to_dict") else vars(swipes_one))
        if swipes_one
        else swipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"swipes_one": swipes_one},
    }
    return res


async def post_swipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostSwipes,
):
    id: Union[int, float] = raw_data.id
    swiper_id: Union[int, float] = raw_data.swiper_id
    swiped_id: Union[int, float] = raw_data.swiped_id
    action: str = raw_data.action
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "id": id,
        "action": action,
        "swiped_id": swiped_id,
        "swiper_id": swiper_id,
        "created_at_dt": created_at_dt,
    }
    new_swipes = models.Swipes(**record_to_be_added)
    db.add(new_swipes)
    db.commit()
    db.refresh(new_swipes)
    swipes_inserted_record = new_swipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"swipes_inserted_record": swipes_inserted_record},
    }
    return res


async def put_swipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSwipesId,
):
    id: Union[int, float] = raw_data.id
    swiper_id: Union[int, float] = raw_data.swiper_id
    swiped_id: Union[int, float] = raw_data.swiped_id
    action: str = raw_data.action
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Swipes)
    query = query.filter(and_(models.Swipes.id == id))
    swipes_edited_record = query.first()

    if swipes_edited_record:
        for key, value in {
            "id": id,
            "action": action,
            "swiped_id": swiped_id,
            "swiper_id": swiper_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(swipes_edited_record, key, value)

        db.commit()

        db.refresh(swipes_edited_record)

        swipes_edited_record = (
            swipes_edited_record.to_dict()
            if hasattr(swipes_edited_record, "to_dict")
            else vars(swipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"swipes_edited_record": swipes_edited_record},
    }
    return res


async def delete_swipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Swipes)
    query = query.filter(and_(models.Swipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        swipes_deleted = record_to_delete.to_dict()
    else:
        swipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"swipes_deleted": swipes_deleted},
    }
    return res


async def put_subscriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubscriptionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_type: str = raw_data.plan_type
    status: str = raw_data.status
    started_at: str = convert_to_datetime(raw_data.started_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    payment_reference: str = raw_data.payment_reference
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))
    subscriptions_edited_record = query.first()

    if subscriptions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "plan_type": plan_type,
            "created_at": created_at,
            "expires_at": expires_at,
            "started_at": started_at,
            "payment_reference": payment_reference,
        }.items():
            setattr(subscriptions_edited_record, key, value)

        db.commit()

        db.refresh(subscriptions_edited_record)

        subscriptions_edited_record = (
            subscriptions_edited_record.to_dict()
            if hasattr(subscriptions_edited_record, "to_dict")
            else vars(subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_edited_record": subscriptions_edited_record},
    }
    return res


async def delete_subscriptions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscriptions_deleted = record_to_delete.to_dict()
    else:
        subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_deleted": subscriptions_deleted},
    }
    return res


async def post_profile_boosts(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfileBoosts,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    started_at: str = convert_to_datetime(raw_data.started_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "is_active": is_active,
        "expires_at": expires_at,
        "started_at": started_at,
    }
    new_profile_boosts = models.ProfileBoosts(**record_to_be_added)
    db.add(new_profile_boosts)
    db.commit()
    db.refresh(new_profile_boosts)
    profile_boosts_inserted_record = new_profile_boosts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_boosts_inserted_record": profile_boosts_inserted_record},
    }
    return res


async def put_profile_boosts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfileBoostsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    started_at: str = convert_to_datetime(raw_data.started_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.ProfileBoosts)
    query = query.filter(and_(models.ProfileBoosts.id == id))
    profile_boosts_edited_record = query.first()

    if profile_boosts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "expires_at": expires_at,
            "started_at": started_at,
        }.items():
            setattr(profile_boosts_edited_record, key, value)

        db.commit()

        db.refresh(profile_boosts_edited_record)

        profile_boosts_edited_record = (
            profile_boosts_edited_record.to_dict()
            if hasattr(profile_boosts_edited_record, "to_dict")
            else vars(profile_boosts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_boosts_edited_record": profile_boosts_edited_record},
    }
    return res


async def delete_profile_boosts_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfileBoosts)
    query = query.filter(and_(models.ProfileBoosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profile_boosts_deleted = record_to_delete.to_dict()
    else:
        profile_boosts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_boosts_deleted": profile_boosts_deleted},
    }
    return res


async def get_messages(request: Request, db: Session):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def get_matches(request: Request, db: Session):

    query = db.query(models.Matches)

    matches_all = query.all()
    matches_all = (
        [new_data.to_dict() for new_data in matches_all] if matches_all else matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_all": matches_all},
    }
    return res


async def get_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    matches_one = query.first()

    matches_one = (
        (
            matches_one.to_dict()
            if hasattr(matches_one, "to_dict")
            else vars(matches_one)
        )
        if matches_one
        else matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_one": matches_one},
    }
    return res


async def post_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostMatches,
):
    id: Union[int, float] = raw_data.id
    user_id_a: Union[int, float] = raw_data.user_id_a
    user_id_b: Union[int, float] = raw_data.user_id_b
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "id": id,
        "status": status,
        "user_id_a": user_id_a,
        "user_id_b": user_id_b,
        "created_at_dt": created_at_dt,
    }
    new_matches = models.Matches(**record_to_be_added)
    db.add(new_matches)
    db.commit()
    db.refresh(new_matches)
    matches_inserted_record = new_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_inserted_record": matches_inserted_record},
    }
    return res


async def put_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMatchesId,
):
    id: Union[int, float] = raw_data.id
    user_id_a: Union[int, float] = raw_data.user_id_a
    user_id_b: Union[int, float] = raw_data.user_id_b
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))
    matches_edited_record = query.first()

    if matches_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id_a": user_id_a,
            "user_id_b": user_id_b,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(matches_edited_record, key, value)

        db.commit()

        db.refresh(matches_edited_record)

        matches_edited_record = (
            matches_edited_record.to_dict()
            if hasattr(matches_edited_record, "to_dict")
            else vars(matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_edited_record": matches_edited_record},
    }
    return res


async def delete_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        matches_deleted = record_to_delete.to_dict()
    else:
        matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_deleted": matches_deleted},
    }
    return res


async def get_user_blocks(request: Request, db: Session):

    query = db.query(models.UserBlocks)

    user_blocks_all = query.all()
    user_blocks_all = (
        [new_data.to_dict() for new_data in user_blocks_all]
        if user_blocks_all
        else user_blocks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_blocks_all": user_blocks_all},
    }
    return res


async def get_user_blocks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserBlocks)
    query = query.filter(and_(models.UserBlocks.id == id))

    user_blocks_one = query.first()

    user_blocks_one = (
        (
            user_blocks_one.to_dict()
            if hasattr(user_blocks_one, "to_dict")
            else vars(user_blocks_one)
        )
        if user_blocks_one
        else user_blocks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_blocks_one": user_blocks_one},
    }
    return res


async def post_user_blocks(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserBlocks,
):
    id: Union[int, float] = raw_data.id
    blocker_id: Union[int, float] = raw_data.blocker_id
    blocked_id: Union[int, float] = raw_data.blocked_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "blocked_id": blocked_id,
        "blocker_id": blocker_id,
        "created_at": created_at,
    }
    new_user_blocks = models.UserBlocks(**record_to_be_added)
    db.add(new_user_blocks)
    db.commit()
    db.refresh(new_user_blocks)
    user_blocks_inserted_record = new_user_blocks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_blocks_inserted_record": user_blocks_inserted_record},
    }
    return res


async def put_user_blocks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserBlocksId,
):
    id: Union[int, float] = raw_data.id
    blocker_id: Union[int, float] = raw_data.blocker_id
    blocked_id: Union[int, float] = raw_data.blocked_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserBlocks)
    query = query.filter(and_(models.UserBlocks.id == id))
    user_blocks_edited_record = query.first()

    if user_blocks_edited_record:
        for key, value in {
            "id": id,
            "blocked_id": blocked_id,
            "blocker_id": blocker_id,
            "created_at": created_at,
        }.items():
            setattr(user_blocks_edited_record, key, value)

        db.commit()

        db.refresh(user_blocks_edited_record)

        user_blocks_edited_record = (
            user_blocks_edited_record.to_dict()
            if hasattr(user_blocks_edited_record, "to_dict")
            else vars(user_blocks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_blocks_edited_record": user_blocks_edited_record},
    }
    return res


async def delete_user_blocks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserBlocks)
    query = query.filter(and_(models.UserBlocks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_blocks_deleted = record_to_delete.to_dict()
    else:
        user_blocks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_blocks_deleted": user_blocks_deleted},
    }
    return res


async def post_interest_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostInterestTags,
):
    id: Union[int, float] = raw_data.id
    tag_name: str = raw_data.tag_name
    category: str = raw_data.category

    record_to_be_added = {"id": id, "category": category, "tag_name": tag_name}
    new_interest_tags = models.InterestTags(**record_to_be_added)
    db.add(new_interest_tags)
    db.commit()
    db.refresh(new_interest_tags)
    interest_tags_inserted_record = new_interest_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interest_tags_inserted_record": interest_tags_inserted_record},
    }
    return res


async def put_interest_tags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutInterestTagsId,
):
    id: Union[int, float] = raw_data.id
    tag_name: str = raw_data.tag_name
    category: str = raw_data.category

    query = db.query(models.InterestTags)
    query = query.filter(and_(models.InterestTags.id == id))
    interest_tags_edited_record = query.first()

    if interest_tags_edited_record:
        for key, value in {
            "id": id,
            "category": category,
            "tag_name": tag_name,
        }.items():
            setattr(interest_tags_edited_record, key, value)

        db.commit()

        db.refresh(interest_tags_edited_record)

        interest_tags_edited_record = (
            interest_tags_edited_record.to_dict()
            if hasattr(interest_tags_edited_record, "to_dict")
            else vars(interest_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interest_tags_edited_record": interest_tags_edited_record},
    }
    return res


async def delete_interest_tags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.InterestTags)
    query = query.filter(and_(models.InterestTags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interest_tags_deleted = record_to_delete.to_dict()
    else:
        interest_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interest_tags_deleted": interest_tags_deleted},
    }
    return res


async def put_like_visibility_log_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLikeVisibilityLogId,
):
    id: Union[int, float] = raw_data.id
    liked_user_id: Union[int, float] = raw_data.liked_user_id
    liker_user_id: Union[int, float] = raw_data.liker_user_id
    swipe_id: Union[int, float] = raw_data.swipe_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.LikeVisibilityLog)
    query = query.filter(and_(models.LikeVisibilityLog.id == id))
    like_visibility_log_edited_record = query.first()

    if like_visibility_log_edited_record:
        for key, value in {
            "id": id,
            "swipe_id": swipe_id,
            "created_at": created_at,
            "liked_user_id": liked_user_id,
            "liker_user_id": liker_user_id,
        }.items():
            setattr(like_visibility_log_edited_record, key, value)

        db.commit()

        db.refresh(like_visibility_log_edited_record)

        like_visibility_log_edited_record = (
            like_visibility_log_edited_record.to_dict()
            if hasattr(like_visibility_log_edited_record, "to_dict")
            else vars(like_visibility_log_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "like_visibility_log_edited_record": like_visibility_log_edited_record
        },
    }
    return res


async def delete_like_visibility_log_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LikeVisibilityLog)
    query = query.filter(and_(models.LikeVisibilityLog.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        like_visibility_log_deleted = record_to_delete.to_dict()
    else:
        like_visibility_log_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"like_visibility_log_deleted": like_visibility_log_deleted},
    }
    return res


async def get_profile_photos(request: Request, db: Session):

    query = db.query(models.ProfilePhotos)

    profile_photos_all = query.all()
    profile_photos_all = (
        [new_data.to_dict() for new_data in profile_photos_all]
        if profile_photos_all
        else profile_photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_photos_all": profile_photos_all},
    }
    return res


async def get_profile_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProfilePhotos)
    query = query.filter(and_(models.ProfilePhotos.id == id))

    profile_photos_one = query.first()

    profile_photos_one = (
        (
            profile_photos_one.to_dict()
            if hasattr(profile_photos_one, "to_dict")
            else vars(profile_photos_one)
        )
        if profile_photos_one
        else profile_photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_photos_one": profile_photos_one},
    }
    return res


async def post_profile_photos(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfilePhotos,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    photo_url: str = raw_data.photo_url
    display_order: Union[int, float] = raw_data.display_order
    is_primary: Union[int, float] = raw_data.is_primary
    uploaded_at: str = convert_to_datetime(raw_data.uploaded_at)

    record_to_be_added = {
        "id": id,
        "photo_url": photo_url,
        "is_primary": is_primary,
        "profile_id": profile_id,
        "uploaded_at": uploaded_at,
        "display_order": display_order,
    }
    new_profile_photos = models.ProfilePhotos(**record_to_be_added)
    db.add(new_profile_photos)
    db.commit()
    db.refresh(new_profile_photos)
    profile_photos_inserted_record = new_profile_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_photos_inserted_record": profile_photos_inserted_record},
    }
    return res


async def put_profile_photos_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilePhotosId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    photo_url: str = raw_data.photo_url
    display_order: Union[int, float] = raw_data.display_order
    is_primary: Union[int, float] = raw_data.is_primary
    uploaded_at: str = convert_to_datetime(raw_data.uploaded_at)

    query = db.query(models.ProfilePhotos)
    query = query.filter(and_(models.ProfilePhotos.id == id))
    profile_photos_edited_record = query.first()

    if profile_photos_edited_record:
        for key, value in {
            "id": id,
            "photo_url": photo_url,
            "is_primary": is_primary,
            "profile_id": profile_id,
            "uploaded_at": uploaded_at,
            "display_order": display_order,
        }.items():
            setattr(profile_photos_edited_record, key, value)

        db.commit()

        db.refresh(profile_photos_edited_record)

        profile_photos_edited_record = (
            profile_photos_edited_record.to_dict()
            if hasattr(profile_photos_edited_record, "to_dict")
            else vars(profile_photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_photos_edited_record": profile_photos_edited_record},
    }
    return res


async def delete_profile_photos_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfilePhotos)
    query = query.filter(and_(models.ProfilePhotos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profile_photos_deleted = record_to_delete.to_dict()
    else:
        profile_photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_photos_deleted": profile_photos_deleted},
    }
    return res


async def get_privacy_settings(request: Request, db: Session):

    query = db.query(models.PrivacySettings)

    privacy_settings_all = query.all()
    privacy_settings_all = (
        [new_data.to_dict() for new_data in privacy_settings_all]
        if privacy_settings_all
        else privacy_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"privacy_settings_all": privacy_settings_all},
    }
    return res


async def get_privacy_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PrivacySettings)
    query = query.filter(and_(models.PrivacySettings.id == id))

    privacy_settings_one = query.first()

    privacy_settings_one = (
        (
            privacy_settings_one.to_dict()
            if hasattr(privacy_settings_one, "to_dict")
            else vars(privacy_settings_one)
        )
        if privacy_settings_one
        else privacy_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"privacy_settings_one": privacy_settings_one},
    }
    return res


async def post_privacy_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostPrivacySettings,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    show_distance: Union[int, float] = raw_data.show_distance
    show_last_active: Union[int, float] = raw_data.show_last_active
    profile_visible: Union[int, float] = raw_data.profile_visible
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "updated_at": updated_at,
        "show_distance": show_distance,
        "profile_visible": profile_visible,
        "show_last_active": show_last_active,
    }
    new_privacy_settings = models.PrivacySettings(**record_to_be_added)
    db.add(new_privacy_settings)
    db.commit()
    db.refresh(new_privacy_settings)
    privacy_settings_inserted_record = new_privacy_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"privacy_settings_inserted_record": privacy_settings_inserted_record},
    }
    return res


async def put_privacy_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPrivacySettingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    show_distance: Union[int, float] = raw_data.show_distance
    show_last_active: Union[int, float] = raw_data.show_last_active
    profile_visible: Union[int, float] = raw_data.profile_visible
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.PrivacySettings)
    query = query.filter(and_(models.PrivacySettings.id == id))
    privacy_settings_edited_record = query.first()

    if privacy_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "updated_at": updated_at,
            "show_distance": show_distance,
            "profile_visible": profile_visible,
            "show_last_active": show_last_active,
        }.items():
            setattr(privacy_settings_edited_record, key, value)

        db.commit()

        db.refresh(privacy_settings_edited_record)

        privacy_settings_edited_record = (
            privacy_settings_edited_record.to_dict()
            if hasattr(privacy_settings_edited_record, "to_dict")
            else vars(privacy_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"privacy_settings_edited_record": privacy_settings_edited_record},
    }
    return res


async def delete_privacy_settings_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.PrivacySettings)
    query = query.filter(and_(models.PrivacySettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        privacy_settings_deleted = record_to_delete.to_dict()
    else:
        privacy_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"privacy_settings_deleted": privacy_settings_deleted},
    }
    return res


async def put_boost_credits_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBoostCreditsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    credits_remaining: Union[int, float] = raw_data.credits_remaining
    last_updated_at: str = convert_to_datetime(raw_data.last_updated_at)

    query = db.query(models.BoostCredits)
    query = query.filter(and_(models.BoostCredits.id == id))
    boost_credits_edited_record = query.first()

    if boost_credits_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_updated_at": last_updated_at,
            "credits_remaining": credits_remaining,
        }.items():
            setattr(boost_credits_edited_record, key, value)

        db.commit()

        db.refresh(boost_credits_edited_record)

        boost_credits_edited_record = (
            boost_credits_edited_record.to_dict()
            if hasattr(boost_credits_edited_record, "to_dict")
            else vars(boost_credits_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boost_credits_edited_record": boost_credits_edited_record},
    }
    return res


async def delete_boost_credits_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BoostCredits)
    query = query.filter(and_(models.BoostCredits.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        boost_credits_deleted = record_to_delete.to_dict()
    else:
        boost_credits_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boost_credits_deleted": boost_credits_deleted},
    }
    return res


async def get_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def post_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessages,
):
    id: Union[int, float] = raw_data.id
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    media_url: str = raw_data.media_url
    is_read: Union[int, float] = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "id": id,
        "content": content,
        "is_read": is_read,
        "match_id": match_id,
        "media_url": media_url,
        "sender_id": sender_id,
        "created_at_dt": created_at_dt,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def put_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessagesId,
):
    id: Union[int, float] = raw_data.id
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    media_url: str = raw_data.media_url
    is_read: Union[int, float] = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "is_read": is_read,
            "match_id": match_id,
            "media_url": media_url,
            "sender_id": sender_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def delete_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def put_profile_prompt_responses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilePromptResponsesId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    prompt_id: Union[int, float] = raw_data.prompt_id
    answer: str = raw_data.answer
    display_order: Union[int, float] = raw_data.display_order
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ProfilePromptResponses)
    query = query.filter(and_(models.ProfilePromptResponses.id == id))
    profile_prompt_responses_edited_record = query.first()

    if profile_prompt_responses_edited_record:
        for key, value in {
            "id": id,
            "answer": answer,
            "prompt_id": prompt_id,
            "created_at": created_at,
            "profile_id": profile_id,
            "display_order": display_order,
        }.items():
            setattr(profile_prompt_responses_edited_record, key, value)

        db.commit()

        db.refresh(profile_prompt_responses_edited_record)

        profile_prompt_responses_edited_record = (
            profile_prompt_responses_edited_record.to_dict()
            if hasattr(profile_prompt_responses_edited_record, "to_dict")
            else vars(profile_prompt_responses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "profile_prompt_responses_edited_record": profile_prompt_responses_edited_record
        },
    }
    return res


async def delete_profile_prompt_responses_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfilePromptResponses)
    query = query.filter(and_(models.ProfilePromptResponses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profile_prompt_responses_deleted = record_to_delete.to_dict()
    else:
        profile_prompt_responses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_prompt_responses_deleted": profile_prompt_responses_deleted},
    }
    return res


async def post_notification_preferences(
    request: Request,
    db: Session,
    raw_data: schemas.PostNotificationPreferences,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    new_match_push: Union[int, float] = raw_data.new_match_push
    new_message_push: Union[int, float] = raw_data.new_message_push
    new_like_push: Union[int, float] = raw_data.new_like_push
    top_picks_push: Union[int, float] = raw_data.top_picks_push
    marketing_emails: Union[int, float] = raw_data.marketing_emails
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "updated_at": updated_at,
        "new_like_push": new_like_push,
        "new_match_push": new_match_push,
        "top_picks_push": top_picks_push,
        "marketing_emails": marketing_emails,
        "new_message_push": new_message_push,
    }
    new_notification_preferences = models.NotificationPreferences(**record_to_be_added)
    db.add(new_notification_preferences)
    db.commit()
    db.refresh(new_notification_preferences)
    notification_preferences_inserted_record = new_notification_preferences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_preferences_inserted_record": notification_preferences_inserted_record
        },
    }
    return res


async def put_notification_preferences_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNotificationPreferencesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    new_match_push: Union[int, float] = raw_data.new_match_push
    new_message_push: Union[int, float] = raw_data.new_message_push
    new_like_push: Union[int, float] = raw_data.new_like_push
    top_picks_push: Union[int, float] = raw_data.top_picks_push
    marketing_emails: Union[int, float] = raw_data.marketing_emails
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))
    notification_preferences_edited_record = query.first()

    if notification_preferences_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "updated_at": updated_at,
            "new_like_push": new_like_push,
            "new_match_push": new_match_push,
            "top_picks_push": top_picks_push,
            "marketing_emails": marketing_emails,
            "new_message_push": new_message_push,
        }.items():
            setattr(notification_preferences_edited_record, key, value)

        db.commit()

        db.refresh(notification_preferences_edited_record)

        notification_preferences_edited_record = (
            notification_preferences_edited_record.to_dict()
            if hasattr(notification_preferences_edited_record, "to_dict")
            else vars(notification_preferences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_preferences_edited_record": notification_preferences_edited_record
        },
    }
    return res


async def delete_notification_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notification_preferences_deleted = record_to_delete.to_dict()
    else:
        notification_preferences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_deleted": notification_preferences_deleted},
    }
    return res


async def get_prompt_library(request: Request, db: Session):

    query = db.query(models.PromptLibrary)

    prompt_library_all = query.all()
    prompt_library_all = (
        [new_data.to_dict() for new_data in prompt_library_all]
        if prompt_library_all
        else prompt_library_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prompt_library_all": prompt_library_all},
    }
    return res


async def get_prompt_library_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PromptLibrary)
    query = query.filter(and_(models.PromptLibrary.id == id))

    prompt_library_one = query.first()

    prompt_library_one = (
        (
            prompt_library_one.to_dict()
            if hasattr(prompt_library_one, "to_dict")
            else vars(prompt_library_one)
        )
        if prompt_library_one
        else prompt_library_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prompt_library_one": prompt_library_one},
    }
    return res


async def post_prompt_library(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromptLibrary,
):
    id: Union[int, float] = raw_data.id
    prompt_text: str = raw_data.prompt_text
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "is_active": is_active,
        "created_at": created_at,
        "prompt_text": prompt_text,
    }
    new_prompt_library = models.PromptLibrary(**record_to_be_added)
    db.add(new_prompt_library)
    db.commit()
    db.refresh(new_prompt_library)
    prompt_library_inserted_record = new_prompt_library.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prompt_library_inserted_record": prompt_library_inserted_record},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "email": email,
        "password": password,
        "created_at": created_at,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at": created_at,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def put_prompt_library_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromptLibraryId,
):
    id: Union[int, float] = raw_data.id
    prompt_text: str = raw_data.prompt_text
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PromptLibrary)
    query = query.filter(and_(models.PromptLibrary.id == id))
    prompt_library_edited_record = query.first()

    if prompt_library_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "created_at": created_at,
            "prompt_text": prompt_text,
        }.items():
            setattr(prompt_library_edited_record, key, value)

        db.commit()

        db.refresh(prompt_library_edited_record)

        prompt_library_edited_record = (
            prompt_library_edited_record.to_dict()
            if hasattr(prompt_library_edited_record, "to_dict")
            else vars(prompt_library_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prompt_library_edited_record": prompt_library_edited_record},
    }
    return res


async def delete_prompt_library_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.PromptLibrary)
    query = query.filter(and_(models.PromptLibrary.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        prompt_library_deleted = record_to_delete.to_dict()
    else:
        prompt_library_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prompt_library_deleted": prompt_library_deleted},
    }
    return res


async def get_profile_interest_tags(request: Request, db: Session):

    query = db.query(models.ProfileInterestTags)

    profile_interest_tags_all = query.all()
    profile_interest_tags_all = (
        [new_data.to_dict() for new_data in profile_interest_tags_all]
        if profile_interest_tags_all
        else profile_interest_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_interest_tags_all": profile_interest_tags_all},
    }
    return res


async def get_profile_interest_tags_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfileInterestTags)
    query = query.filter(and_(models.ProfileInterestTags.id == id))

    profile_interest_tags_one = query.first()

    profile_interest_tags_one = (
        (
            profile_interest_tags_one.to_dict()
            if hasattr(profile_interest_tags_one, "to_dict")
            else vars(profile_interest_tags_one)
        )
        if profile_interest_tags_one
        else profile_interest_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_interest_tags_one": profile_interest_tags_one},
    }
    return res


async def post_profile_interest_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfileInterestTags,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    tag_id: Union[int, float] = raw_data.tag_id

    record_to_be_added = {"id": id, "tag_id": tag_id, "profile_id": profile_id}
    new_profile_interest_tags = models.ProfileInterestTags(**record_to_be_added)
    db.add(new_profile_interest_tags)
    db.commit()
    db.refresh(new_profile_interest_tags)
    profile_interest_tags_inserted_record = new_profile_interest_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "profile_interest_tags_inserted_record": profile_interest_tags_inserted_record
        },
    }
    return res


async def put_profile_interest_tags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfileInterestTagsId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    tag_id: Union[int, float] = raw_data.tag_id

    query = db.query(models.ProfileInterestTags)
    query = query.filter(and_(models.ProfileInterestTags.id == id))
    profile_interest_tags_edited_record = query.first()

    if profile_interest_tags_edited_record:
        for key, value in {
            "id": id,
            "tag_id": tag_id,
            "profile_id": profile_id,
        }.items():
            setattr(profile_interest_tags_edited_record, key, value)

        db.commit()

        db.refresh(profile_interest_tags_edited_record)

        profile_interest_tags_edited_record = (
            profile_interest_tags_edited_record.to_dict()
            if hasattr(profile_interest_tags_edited_record, "to_dict")
            else vars(profile_interest_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "profile_interest_tags_edited_record": profile_interest_tags_edited_record
        },
    }
    return res


async def delete_profile_interest_tags_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProfileInterestTags)
    query = query.filter(and_(models.ProfileInterestTags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profile_interest_tags_deleted = record_to_delete.to_dict()
    else:
        profile_interest_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_interest_tags_deleted": profile_interest_tags_deleted},
    }
    return res
