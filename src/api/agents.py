"""
Agents API router
CRUD operations for AI agents
"""

from fastapi import APIRouter, HTTPException
from typing import List

# Create router
router = APIRouter()

# Stub implementations - to be replaced in Phase 3
@router.get("/", response_model=List[dict])
async def list_agents():
    """List all agents"""
    return []

@router.get("/{agent_id}")
async def get_agent(agent_id: str):
    """Get a specific agent"""
    raise HTTPException(status_code=404, detail="Agent not found")

@router.post("/")
async def create_agent(data: dict):
    """Create a new agent"""
    return {"id": "stub", "status": "created"}

@router.put("/{agent_id}")
async def update_agent(agent_id: str, data: dict):
    """Update an agent"""
    return {"id": agent_id, "status": "updated"}

@router.delete("/{agent_id}")
async def delete_agent(agent_id: str):
    """Delete an agent"""
    return {"id": agent_id, "status": "deleted"}
