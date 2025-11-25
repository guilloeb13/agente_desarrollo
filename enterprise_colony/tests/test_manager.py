"""
Tests for Agent Manager
"""

import pytest
import asyncio
from enterprise_colony.manager.agent_manager import EnterpriseAgentManager
from enterprise_colony.manager.task_router import TaskPriority
from enterprise_colony.manager.memory import ColonyMemory, MemoryType


class MockAgent:
    """Mock agent for testing"""

    def __init__(self, name: str):
        self.name = name

    def process(self, description: str):
        return {
            "agent": self.name,
            "result": f"Processed: {description}",
            "status": "success"
        }


@pytest.fixture
def manager():
    """Create test manager"""
    return EnterpriseAgentManager()


@pytest.fixture
def memory():
    """Create test memory"""
    return ColonyMemory()


def test_agent_registration(manager):
    """Test agent registration"""
    agent = MockAgent("test_agent")
    agent_id = manager.register_agent(
        agent_instance=agent,
        agent_type="test",
        name="Test Agent",
        description="Test agent for testing"
    )

    assert agent_id is not None
    assert len(manager._agents) == 1
    assert manager.get_agent_by_type("test") is not None


def test_memory_storage(memory):
    """Test memory storage and retrieval"""
    memory.store(
        memory_id="test_001",
        memory_type=MemoryType.SHORT_TERM,
        category="test",
        content={"key": "value"},
        task_id="task_123"
    )

    retrieved = memory.retrieve("test_001")
    assert retrieved is not None
    assert retrieved.content["key"] == "value"


def test_memory_approval(memory):
    """Test memory approval process"""
    memory.store(
        memory_id="test_002",
        memory_type=MemoryType.SHORT_TERM,
        category="test",
        content={"decision": "important"}
    )

    success = memory.approve("test_002", promote_to_long_term=True)
    assert success is True

    retrieved = memory.retrieve("test_002")
    assert retrieved.memory_type == MemoryType.LONG_TERM
    assert retrieved.approved_by_human is True


def test_colony_status(manager):
    """Test getting colony status"""
    status = manager.get_colony_status()

    assert "timestamp" in status
    assert "agents" in status
    assert "tasks" in status
    assert "memory" in status


@pytest.mark.asyncio
async def test_task_submission(manager):
    """Test task submission"""
    # Register a mock agent
    agent = MockAgent("test_agent")
    manager.register_agent(agent, "test", "Test Agent", "Test")

    # Submit task
    task = await manager.submit_task(
        description="Test task",
        priority=TaskPriority.MEDIUM
    )

    assert task is not None
    assert task.description == "Test task"
    assert task.priority == TaskPriority.MEDIUM


def test_memory_query(memory):
    """Test memory querying"""
    # Store multiple entries
    for i in range(5):
        memory.store(
            memory_id=f"test_{i}",
            memory_type=MemoryType.SHORT_TERM,
            category="test",
            content={"index": i}
        )

    # Query
    results = memory.query(category="test")
    assert len(results) == 5


def test_memory_stats(memory):
    """Test memory statistics"""
    memory.store("test_1", MemoryType.SHORT_TERM, "cat1", {})
    memory.store("test_2", MemoryType.LONG_TERM, "cat2", {})

    stats = memory.get_stats()
    assert stats["short_term_count"] == 1
    assert stats["long_term_count"] == 1
    assert stats["total_count"] == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
