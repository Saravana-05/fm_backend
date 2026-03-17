from sqlalchemy import JSON, Column, DateTime, String, Integer, Text, Boolean, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from app.database import Base
import uuid


# USERS 
class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    email = Column(String(255), unique=True, index=True)
    password_hash = Column(Text)

    name = Column(String(255))
    role = Column(String(50), default="founder")

    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)


class UserSession(Base):
    __tablename__ = "user_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36))
    refresh_token = Column(Text)
    device_info = Column(Text)
    ip_address = Column(String(100))
    
# PROFILES 
class Profile(Base):
    __tablename__ = "profiles"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    user_id = Column(String(36))
    headline = Column(Text)
    bio = Column(Text)

    location = Column(String(255))
    experience_years = Column(Integer)

    profile_image = Column(Text)
    linkedin_url = Column(Text)
    portfolio_url = Column(Text)

class ProfileVerification(Base):
    __tablename__ = "profile_verifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36))
    status = Column(String(50))
    verified_at = Column(DateTime)

class ProfileMedia(Base):
    __tablename__ = "profile_media"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36))
    media_url = Column(Text)
    media_type = Column(String(50))

# SKILLS
class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))


# USER SKILLS
class UserSkill(Base):
    __tablename__ = "user_skills"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    skill_id = Column(Integer)
    level = Column(Integer)


# INDUSTRIES
class Industry(Base):
    __tablename__ = "industries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))


# USER INDUSTRIES
class UserIndustry(Base):
    __tablename__ = "user_industries"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    industry_id = Column(Integer)


# ROLES
class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))


# DESIRED ROLES
class DesiredRole(Base):
    __tablename__ = "desired_roles"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    role_id = Column(Integer)


# COMMITMENT LEVELS
class CommitmentLevel(Base):
    __tablename__ = "commitment_levels"

    id = Column(Integer, primary_key=True, autoincrement=True)
    level_name = Column(String(100))


# USER COMMITMENTS
class UserCommitment(Base):
    __tablename__ = "user_commitments"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    commitment_id = Column(Integer)


# FUNDING TYPES
class FundingType(Base):
    __tablename__ = "funding_types"

    id = Column(Integer, primary_key=True, autoincrement=True)
    type_name = Column(String(100))


# USER FUNDING
class UserFundingPreference(Base):
    __tablename__ = "user_funding_preferences"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    funding_id = Column(Integer)


# WORK STYLES
class WorkStyle(Base):
    __tablename__ = "work_styles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))


# USER WORK STYLES
class UserWorkStyle(Base):
    __tablename__ = "user_work_styles"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    work_style_id = Column(Integer)


# SWIPES
class Swipe(Base):
    __tablename__ = "swipes"

    id = Column(Integer, primary_key=True, autoincrement=True)

    swiper_id = Column(String(36))
    swiped_id = Column(String(36))

    action = Column(String(20))


# MATCHES
class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user1_id = Column(String(36))
    user2_id = Column(String(36))

    match_score = Column(Integer)
    
# MATCH SCORES
class MatchScore(Base):
    __tablename__ = "match_scores"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user1_id = Column(String(36))
    user2_id = Column(String(36))

    skill_score = Column(Integer)
    industry_score = Column(Integer)
    commitment_score = Column(Integer)
    workstyle_score = Column(Integer)

    total_score = Column(Integer)
    
# CONVERSATIONS
class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    match_id = Column(Integer)


# MESSAGES
class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)

    conversation_id = Column(Integer)
    sender_id = Column(String(36))

    message = Column(Text)


# NOTIFICATIONS
class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    message = Column(Text)

    is_read = Column(Boolean, default=False)


# REPORTS
class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, autoincrement=True)

    reporter_id = Column(String(36))
    reported_id = Column(String(36))

    reason = Column(Text)

# BLOCKED USERS
class Block(Base):
    __tablename__ = "blocked_users"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    blocked_user_id = Column(String(36))


# STARTUP IDEAS
class StartupIdea(Base):
    __tablename__ = "startup_ideas"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))

    title = Column(String(255))
    description = Column(Text)

    stage = Column(String(100))

# MEETINGS
class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user1_id = Column(String(36))
    user2_id = Column(String(36))

    meeting_link = Column(Text)
    scheduled_time = Column(DateTime)
    
# ANALYTICS EVENTS
class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(String(36))
    event_name = Column(String(100))

    event_data = Column(JSON)