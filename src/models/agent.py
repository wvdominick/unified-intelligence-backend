"""
Agent SQLAlchemy model
"""

from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import datetime

# Stub implementation - to be implemented in Phase 2
class Agent:
    """Agent model stub"""
    id = None
    name = None
    description = None
    github_repo = None
    created_at = None
    updated_at = None
    status = None

    # Relationships (to be defined)
    dependencies = []
    assigned_tools = []
    permissions = []
