from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class BoostCredits(BaseModel):
    id: int
    user_id: int
    credits_remaining: int
    last_updated_at: Optional[str]=None


class ReadBoostCredits(BaseModel):
    id: int
    user_id: int
    credits_remaining: int
    last_updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class DailyTopPicks(BaseModel):
    id: int
    user_id: int
    picked_user_id: int
    pick_date: str
    compatibility_score: Optional[float]=None
    created_at: Optional[str]=None


class ReadDailyTopPicks(BaseModel):
    id: int
    user_id: int
    picked_user_id: int
    pick_date: str
    compatibility_score: Optional[float]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class InterestTags(BaseModel):
    id: int
    tag_name: str
    category: Optional[str]=None


class ReadInterestTags(BaseModel):
    id: int
    tag_name: str
    category: Optional[str]=None
    class Config:
        from_attributes = True


class LikeVisibilityLog(BaseModel):
    id: int
    liked_user_id: int
    liker_user_id: int
    swipe_id: int
    created_at: Optional[str]=None


class ReadLikeVisibilityLog(BaseModel):
    id: int
    liked_user_id: int
    liker_user_id: int
    swipe_id: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class MatchPreferences(BaseModel):
    id: int
    user_id: int
    min_age: int
    max_age: int
    max_distance_km: int
    preferred_gender: Optional[str]=None
    updated_at: Optional[str]=None


class ReadMatchPreferences(BaseModel):
    id: int
    user_id: int
    min_age: int
    max_age: int
    max_distance_km: int
    preferred_gender: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    id: int
    user_id_a: int
    user_id_b: int
    status: str
    created_at_dt: Optional[str]=None


class ReadMatches(BaseModel):
    id: int
    user_id_a: int
    user_id_b: int
    status: str
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    id: int
    match_id: int
    sender_id: int
    content: Optional[str]=None
    media_url: Optional[str]=None
    is_read: int
    created_at_dt: Optional[str]=None


class ReadMessages(BaseModel):
    id: int
    match_id: int
    sender_id: int
    content: Optional[str]=None
    media_url: Optional[str]=None
    is_read: int
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class NotificationPreferences(BaseModel):
    id: int
    user_id: int
    new_match_push: int
    new_message_push: int
    new_like_push: int
    top_picks_push: int
    marketing_emails: int
    updated_at: Optional[str]=None


class ReadNotificationPreferences(BaseModel):
    id: int
    user_id: int
    new_match_push: int
    new_message_push: int
    new_like_push: int
    top_picks_push: int
    marketing_emails: int
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class PrivacySettings(BaseModel):
    id: int
    user_id: int
    show_distance: int
    show_last_active: int
    profile_visible: int
    updated_at: Optional[str]=None


class ReadPrivacySettings(BaseModel):
    id: int
    user_id: int
    show_distance: int
    show_last_active: int
    profile_visible: int
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ProfileBoosts(BaseModel):
    id: int
    user_id: int
    started_at: str
    expires_at: str
    is_active: int


class ReadProfileBoosts(BaseModel):
    id: int
    user_id: int
    started_at: str
    expires_at: str
    is_active: int
    class Config:
        from_attributes = True


class ProfileInterestTags(BaseModel):
    id: int
    profile_id: int
    tag_id: int


class ReadProfileInterestTags(BaseModel):
    id: int
    profile_id: int
    tag_id: int
    class Config:
        from_attributes = True


class ProfilePhotos(BaseModel):
    id: int
    profile_id: int
    photo_url: str
    display_order: int
    is_primary: int
    uploaded_at: Optional[str]=None


class ReadProfilePhotos(BaseModel):
    id: int
    profile_id: int
    photo_url: str
    display_order: int
    is_primary: int
    uploaded_at: Optional[str]=None
    class Config:
        from_attributes = True


class ProfilePromptResponses(BaseModel):
    id: int
    profile_id: int
    prompt_id: int
    answer: str
    display_order: int
    created_at: Optional[str]=None


class ReadProfilePromptResponses(BaseModel):
    id: int
    profile_id: int
    prompt_id: int
    answer: str
    display_order: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    id: int
    user_id: int
    display_name: str
    date_of_birth: str
    gender: str
    sexual_orientation: Optional[str]=None
    bio: Optional[str]=None
    relationship_intent: Optional[str]=None
    height: Optional[Union[int, float]]=None
    education: Optional[str]=None
    job_title: Optional[str]=None
    location_city: Optional[str]=None
    location_lat: Optional[float]=None
    location_lng: Optional[float]=None
    is_verified: int
    visibility_status: str
    updated_at: Optional[str]=None


class ReadProfiles(BaseModel):
    id: int
    user_id: int
    display_name: str
    date_of_birth: str
    gender: str
    sexual_orientation: Optional[str]=None
    bio: Optional[str]=None
    relationship_intent: Optional[str]=None
    height: Optional[Union[int, float]]=None
    education: Optional[str]=None
    job_title: Optional[str]=None
    location_city: Optional[str]=None
    location_lat: Optional[float]=None
    location_lng: Optional[float]=None
    is_verified: int
    visibility_status: str
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class PromptLibrary(BaseModel):
    id: int
    prompt_text: str
    is_active: int
    created_at: Optional[str]=None


class ReadPromptLibrary(BaseModel):
    id: int
    prompt_text: str
    is_active: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    id: int
    user_id: int
    plan_type: str
    status: str
    started_at: str
    expires_at: str
    payment_reference: Optional[str]=None
    created_at: Optional[str]=None


class ReadSubscriptions(BaseModel):
    id: int
    user_id: int
    plan_type: str
    status: str
    started_at: str
    expires_at: str
    payment_reference: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Swipes(BaseModel):
    id: int
    swiper_id: int
    swiped_id: int
    action: str
    created_at_dt: Optional[str]=None


class ReadSwipes(BaseModel):
    id: int
    swiper_id: int
    swiped_id: int
    action: str
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class UserBlocks(BaseModel):
    id: int
    blocker_id: int
    blocked_id: int
    created_at: Optional[str]=None


class ReadUserBlocks(BaseModel):
    id: int
    blocker_id: int
    blocked_id: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class UserReports(BaseModel):
    id: int
    reporter_id: int
    reported_id: int
    reason: str
    details: Optional[str]=None
    status: str
    created_at: Optional[str]=None


class ReadUserReports(BaseModel):
    id: int
    reporter_id: int
    reported_id: int
    reason: str
    details: Optional[str]=None
    status: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostDailyTopPicks(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    picked_user_id: Union[int, float] = Field(...)
    pick_date: str = Field(..., max_length=100)
    compatibility_score: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatchPreferences(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    min_age: Union[int, float] = Field(...)
    max_age: Union[int, float] = Field(...)
    max_distance_km: Union[int, float] = Field(...)
    preferred_gender: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    plan_type: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    started_at: str = Field(..., max_length=100)
    expires_at: str = Field(..., max_length=100)
    payment_reference: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfilePromptResponses(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    prompt_id: Union[int, float] = Field(...)
    answer: str = Field(..., max_length=100)
    display_order: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserReports(BaseModel):
    id: Union[int, float] = Field(...)
    reporter_id: Union[int, float] = Field(...)
    reported_id: Union[int, float] = Field(...)
    reason: str = Field(..., max_length=100)
    details: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserReportsId(BaseModel):
    id: Union[int, float] = Field(...)
    reporter_id: Union[int, float] = Field(...)
    reported_id: Union[int, float] = Field(...)
    reason: str = Field(..., max_length=100)
    details: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLikeVisibilityLog(BaseModel):
    id: Union[int, float] = Field(...)
    liked_user_id: Union[int, float] = Field(...)
    liker_user_id: Union[int, float] = Field(...)
    swipe_id: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    date_of_birth: str = Field(..., max_length=100)
    gender: str = Field(..., max_length=50)
    sexual_orientation: Optional[str]=None
    bio: Optional[str]=None
    relationship_intent: Optional[str]=None
    height: Optional[Union[int, float]]=None
    education: Optional[str]=None
    job_title: Optional[str]=None
    location_city: Optional[str]=None
    location_lat: Optional[Any]=None
    location_lng: Optional[Any]=None
    is_verified: Union[int, float] = Field(...)
    visibility_status: str = Field(..., max_length=20)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    date_of_birth: str = Field(..., max_length=100)
    gender: str = Field(..., max_length=50)
    sexual_orientation: Optional[str]=None
    bio: Optional[str]=None
    relationship_intent: Optional[str]=None
    height: Optional[Union[int, float]]=None
    education: Optional[str]=None
    job_title: Optional[str]=None
    location_city: Optional[str]=None
    location_lat: Optional[Any]=None
    location_lng: Optional[Any]=None
    is_verified: Union[int, float] = Field(...)
    visibility_status: str = Field(..., max_length=20)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBoostCredits(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    credits_remaining: Union[int, float] = Field(...)
    last_updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchPreferencesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    min_age: Union[int, float] = Field(...)
    max_age: Union[int, float] = Field(...)
    max_distance_km: Union[int, float] = Field(...)
    preferred_gender: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyTopPicksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    picked_user_id: Union[int, float] = Field(...)
    pick_date: str = Field(..., max_length=100)
    compatibility_score: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSwipes(BaseModel):
    id: Union[int, float] = Field(...)
    swiper_id: Union[int, float] = Field(...)
    swiped_id: Union[int, float] = Field(...)
    action: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSwipesId(BaseModel):
    id: Union[int, float] = Field(...)
    swiper_id: Union[int, float] = Field(...)
    swiped_id: Union[int, float] = Field(...)
    action: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    plan_type: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    started_at: str = Field(..., max_length=100)
    expires_at: str = Field(..., max_length=100)
    payment_reference: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfileBoosts(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    started_at: str = Field(..., max_length=100)
    expires_at: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutProfileBoostsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    started_at: str = Field(..., max_length=100)
    expires_at: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    id: Union[int, float] = Field(...)
    user_id_a: Union[int, float] = Field(...)
    user_id_b: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id_a: Union[int, float] = Field(...)
    user_id_b: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserBlocks(BaseModel):
    id: Union[int, float] = Field(...)
    blocker_id: Union[int, float] = Field(...)
    blocked_id: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserBlocksId(BaseModel):
    id: Union[int, float] = Field(...)
    blocker_id: Union[int, float] = Field(...)
    blocked_id: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterestTags(BaseModel):
    id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=100)
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PutInterestTagsId(BaseModel):
    id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=100)
    category: Optional[str]=None

    class Config:
        from_attributes = True



class PutLikeVisibilityLogId(BaseModel):
    id: Union[int, float] = Field(...)
    liked_user_id: Union[int, float] = Field(...)
    liker_user_id: Union[int, float] = Field(...)
    swipe_id: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfilePhotos(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    photo_url: str = Field(..., max_length=500)
    display_order: Union[int, float] = Field(...)
    is_primary: Union[int, float] = Field(...)
    uploaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilePhotosId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    photo_url: str = Field(..., max_length=500)
    display_order: Union[int, float] = Field(...)
    is_primary: Union[int, float] = Field(...)
    uploaded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPrivacySettings(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    show_distance: Union[int, float] = Field(...)
    show_last_active: Union[int, float] = Field(...)
    profile_visible: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPrivacySettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    show_distance: Union[int, float] = Field(...)
    show_last_active: Union[int, float] = Field(...)
    profile_visible: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBoostCreditsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    credits_remaining: Union[int, float] = Field(...)
    last_updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    id: Union[int, float] = Field(...)
    match_id: Union[int, float] = Field(...)
    sender_id: Union[int, float] = Field(...)
    content: Optional[str]=None
    media_url: Optional[str]=None
    is_read: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    match_id: Union[int, float] = Field(...)
    sender_id: Union[int, float] = Field(...)
    content: Optional[str]=None
    media_url: Optional[str]=None
    is_read: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilePromptResponsesId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    prompt_id: Union[int, float] = Field(...)
    answer: str = Field(..., max_length=100)
    display_order: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotificationPreferences(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    new_match_push: Union[int, float] = Field(...)
    new_message_push: Union[int, float] = Field(...)
    new_like_push: Union[int, float] = Field(...)
    top_picks_push: Union[int, float] = Field(...)
    marketing_emails: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationPreferencesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    new_match_push: Union[int, float] = Field(...)
    new_message_push: Union[int, float] = Field(...)
    new_like_push: Union[int, float] = Field(...)
    top_picks_push: Union[int, float] = Field(...)
    marketing_emails: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromptLibrary(BaseModel):
    id: Union[int, float] = Field(...)
    prompt_text: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromptLibraryId(BaseModel):
    id: Union[int, float] = Field(...)
    prompt_text: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfileInterestTags(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutProfileInterestTagsId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDailyTopPicksIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_top_picks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_match_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInterestTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_interest_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilePromptResponsesIdQueryParams(BaseModel):
    """Query parameter validation for get_profile_prompt_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLikeVisibilityLogIdQueryParams(BaseModel):
    """Query parameter validation for get_like_visibility_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBoostCreditsIdQueryParams(BaseModel):
    """Query parameter validation for get_boost_credits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_match_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyTopPicksIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_top_picks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfileBoostsIdQueryParams(BaseModel):
    """Query parameter validation for get_profile_boosts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSwipesIdQueryParams(BaseModel):
    """Query parameter validation for get_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSwipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfileBoostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_profile_boosts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserBlocksIdQueryParams(BaseModel):
    """Query parameter validation for get_user_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserBlocksIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInterestTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interest_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLikeVisibilityLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_like_visibility_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilePhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_profile_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_profile_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPrivacySettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_privacy_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePrivacySettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_privacy_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBoostCreditsIdQueryParams(BaseModel):
    """Query parameter validation for delete_boost_credits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilePromptResponsesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profile_prompt_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromptLibraryIdQueryParams(BaseModel):
    """Query parameter validation for get_prompt_library_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromptLibraryIdQueryParams(BaseModel):
    """Query parameter validation for delete_prompt_library_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfileInterestTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_profile_interest_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfileInterestTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_profile_interest_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
