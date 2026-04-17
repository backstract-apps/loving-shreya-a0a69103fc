from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class BoostCredits(Base):
    __tablename__ = "boost_credits"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    credits_remaining = Column(Integer)
    last_updated_at = Column(String, nullable=True)


class DailyTopPicks(Base):
    __tablename__ = "daily_top_picks"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    picked_user_id = Column(Integer)
    pick_date = Column(String)
    compatibility_score = Column(Float, nullable=True)
    created_at = Column(String, nullable=True)


class InterestTags(Base):
    __tablename__ = "interest_tags"

    id = Column(Integer, primary_key=True)
    tag_name = Column(String)
    category = Column(String, nullable=True)


class LikeVisibilityLog(Base):
    __tablename__ = "like_visibility_log"

    id = Column(Integer, primary_key=True)
    liked_user_id = Column(Integer)
    liker_user_id = Column(Integer)
    swipe_id = Column(Integer)
    created_at = Column(String, nullable=True)


class MatchPreferences(Base):
    __tablename__ = "match_preferences"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    min_age = Column(Integer)
    max_age = Column(Integer)
    max_distance_km = Column(Integer)
    preferred_gender = Column(String, nullable=True)
    updated_at = Column(String, nullable=True)


class Matches(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True)
    user_id_a = Column(Integer)
    user_id_b = Column(Integer)
    status = Column(String)
    created_at_dt = Column(String, nullable=True)


class Messages(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    match_id = Column(Integer)
    sender_id = Column(Integer)
    content = Column(String, nullable=True)
    media_url = Column(String, nullable=True)
    is_read = Column(Integer)
    created_at_dt = Column(String, nullable=True)


class NotificationPreferences(Base):
    __tablename__ = "notification_preferences"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    new_match_push = Column(Integer)
    new_message_push = Column(Integer)
    new_like_push = Column(Integer)
    top_picks_push = Column(Integer)
    marketing_emails = Column(Integer)
    updated_at = Column(String, nullable=True)


class PrivacySettings(Base):
    __tablename__ = "privacy_settings"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    show_distance = Column(Integer)
    show_last_active = Column(Integer)
    profile_visible = Column(Integer)
    updated_at = Column(String, nullable=True)


class ProfileBoosts(Base):
    __tablename__ = "profile_boosts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    started_at = Column(String)
    expires_at = Column(String)
    is_active = Column(Integer)


class ProfileInterestTags(Base):
    __tablename__ = "profile_interest_tags"

    id = Column(Integer, primary_key=True)
    profile_id = Column(Integer)
    tag_id = Column(Integer)


class ProfilePhotos(Base):
    __tablename__ = "profile_photos"

    id = Column(Integer, primary_key=True)
    profile_id = Column(Integer)
    photo_url = Column(String)
    display_order = Column(Integer)
    is_primary = Column(Integer)
    uploaded_at = Column(String, nullable=True)


class ProfilePromptResponses(Base):
    __tablename__ = "profile_prompt_responses"

    id = Column(Integer, primary_key=True)
    profile_id = Column(Integer)
    prompt_id = Column(Integer)
    answer = Column(String)
    display_order = Column(Integer)
    created_at = Column(String, nullable=True)


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    display_name = Column(String)
    date_of_birth = Column(String)
    gender = Column(String)
    sexual_orientation = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    relationship_intent = Column(String, nullable=True)
    height = Column(Integer, nullable=True)
    education = Column(String, nullable=True)
    job_title = Column(String, nullable=True)
    location_city = Column(String, nullable=True)
    location_lat = Column(Float, nullable=True)
    location_lng = Column(Float, nullable=True)
    is_verified = Column(Integer)
    visibility_status = Column(String)
    updated_at = Column(String, nullable=True)


class PromptLibrary(Base):
    __tablename__ = "prompt_library"

    id = Column(Integer, primary_key=True)
    prompt_text = Column(String)
    is_active = Column(Integer)
    created_at = Column(String, nullable=True)


class Subscriptions(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    plan_type = Column(String)
    status = Column(String)
    started_at = Column(String)
    expires_at = Column(String)
    payment_reference = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class Swipes(Base):
    __tablename__ = "swipes"

    id = Column(Integer, primary_key=True)
    swiper_id = Column(Integer)
    swiped_id = Column(Integer)
    action = Column(String)
    created_at_dt = Column(String, nullable=True)


class UserBlocks(Base):
    __tablename__ = "user_blocks"

    id = Column(Integer, primary_key=True)
    blocker_id = Column(Integer)
    blocked_id = Column(Integer)
    created_at = Column(String, nullable=True)


class UserReports(Base):
    __tablename__ = "user_reports"

    id = Column(Integer, primary_key=True)
    reporter_id = Column(Integer)
    reported_id = Column(Integer)
    reason = Column(String)
    details = Column(String, nullable=True)
    status = Column(String)
    created_at = Column(String, nullable=True)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String)
    password = Column(String)
    created_at = Column(String, nullable=True)


