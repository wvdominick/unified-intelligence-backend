"""
Workflow SQLAlchemy model
"""

from sqlalchemy import Column, String, DateTime, Text, ForeignKey, Integer, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import datetime

# Stub implementation - to be implemented in Phase 2
class Workflow:
    """Workflow model stub"""
    id = None
    name = None
    description = None
    sequence = None  # JSON steps
    created_at = None

class WorkflowStep:
    """Workflow step model stub"""
    id = None
    workflow_id = None
    type = None  # 'agent' or 'tool'
    entity_id = None
    order = None
    config = None  # JSON
