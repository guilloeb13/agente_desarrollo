"""
Colony Memory System - Short-term and Long-term Memory Management
"""

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict
from enum import Enum
import threading


class MemoryType(str, Enum):
    SHORT_TERM = "short_term"
    LONG_TERM = "long_term"


@dataclass
class MemoryEntry:
    """Single memory entry"""
    id: str
    memory_type: MemoryType
    category: str
    content: Dict[str, Any]
    agent_id: Optional[str]
    task_id: Optional[str]
    timestamp: str
    approved_by_human: bool = False
    tags: List[str] = None

    def __post_init__(self):
        if self.tags is None:
            self.tags = []


class ColonyMemory:
    """
    Enterprise Colony Memory System

    Manages both short-term (task state) and long-term (approved decisions) memory
    with optional SQLite persistence.
    """

    def __init__(self, persist_path: Optional[str] = None):
        self.persist_path = persist_path
        self._short_term: Dict[str, MemoryEntry] = {}
        self._long_term: Dict[str, MemoryEntry] = {}
        self._lock = threading.RLock()

        if persist_path:
            self._init_database()
            self._load_from_database()

    def _init_database(self):
        """Initialize SQLite database for persistence"""
        db_path = Path(self.persist_path)
        db_path.parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(self.persist_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memory (
                id TEXT PRIMARY KEY,
                memory_type TEXT NOT NULL,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                agent_id TEXT,
                task_id TEXT,
                timestamp TEXT NOT NULL,
                approved_by_human INTEGER DEFAULT 0,
                tags TEXT
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_memory_type ON memory(memory_type)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_category ON memory(category)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_agent_id ON memory(agent_id)
        """)
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_task_id ON memory(task_id)
        """)

        conn.commit()
        conn.close()

    def _load_from_database(self):
        """Load existing memories from database"""
        conn = sqlite3.connect(self.persist_path)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM memory")
        rows = cursor.fetchall()

        for row in rows:
            entry = MemoryEntry(
                id=row[0],
                memory_type=MemoryType(row[1]),
                category=row[2],
                content=json.loads(row[3]),
                agent_id=row[4],
                task_id=row[5],
                timestamp=row[6],
                approved_by_human=bool(row[7]),
                tags=json.loads(row[8]) if row[8] else []
            )

            if entry.memory_type == MemoryType.SHORT_TERM:
                self._short_term[entry.id] = entry
            else:
                self._long_term[entry.id] = entry

        conn.close()

    def _persist_entry(self, entry: MemoryEntry):
        """Persist a single entry to database"""
        if not self.persist_path:
            return

        conn = sqlite3.connect(self.persist_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR REPLACE INTO memory
            (id, memory_type, category, content, agent_id, task_id, timestamp, approved_by_human, tags)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            entry.id,
            entry.memory_type.value,
            entry.category,
            json.dumps(entry.content),
            entry.agent_id,
            entry.task_id,
            entry.timestamp,
            int(entry.approved_by_human),
            json.dumps(entry.tags)
        ))

        conn.commit()
        conn.close()

    def store(
        self,
        memory_id: str,
        memory_type: MemoryType,
        category: str,
        content: Dict[str, Any],
        agent_id: Optional[str] = None,
        task_id: Optional[str] = None,
        tags: Optional[List[str]] = None
    ) -> MemoryEntry:
        """Store a new memory entry"""
        with self._lock:
            entry = MemoryEntry(
                id=memory_id,
                memory_type=memory_type,
                category=category,
                content=content,
                agent_id=agent_id,
                task_id=task_id,
                timestamp=datetime.utcnow().isoformat(),
                tags=tags or []
            )

            if memory_type == MemoryType.SHORT_TERM:
                self._short_term[memory_id] = entry
            else:
                self._long_term[memory_id] = entry

            self._persist_entry(entry)
            return entry

    def retrieve(self, memory_id: str) -> Optional[MemoryEntry]:
        """Retrieve a specific memory by ID"""
        with self._lock:
            if memory_id in self._short_term:
                return self._short_term[memory_id]
            return self._long_term.get(memory_id)

    def query(
        self,
        memory_type: Optional[MemoryType] = None,
        category: Optional[str] = None,
        agent_id: Optional[str] = None,
        task_id: Optional[str] = None,
        tags: Optional[List[str]] = None,
        approved_only: bool = False
    ) -> List[MemoryEntry]:
        """Query memories with filters"""
        with self._lock:
            results = []

            sources = []
            if memory_type == MemoryType.SHORT_TERM:
                sources = [self._short_term]
            elif memory_type == MemoryType.LONG_TERM:
                sources = [self._long_term]
            else:
                sources = [self._short_term, self._long_term]

            for source in sources:
                for entry in source.values():
                    if category and entry.category != category:
                        continue
                    if agent_id and entry.agent_id != agent_id:
                        continue
                    if task_id and entry.task_id != task_id:
                        continue
                    if approved_only and not entry.approved_by_human:
                        continue
                    if tags and not any(tag in entry.tags for tag in tags):
                        continue
                    results.append(entry)

            return sorted(results, key=lambda x: x.timestamp, reverse=True)

    def approve(self, memory_id: str, promote_to_long_term: bool = True) -> bool:
        """Approve a memory entry (human validation)"""
        with self._lock:
            entry = self.retrieve(memory_id)
            if not entry:
                return False

            entry.approved_by_human = True

            if promote_to_long_term and entry.memory_type == MemoryType.SHORT_TERM:
                del self._short_term[memory_id]
                entry.memory_type = MemoryType.LONG_TERM
                self._long_term[memory_id] = entry

            self._persist_entry(entry)
            return True

    def delete(self, memory_id: str) -> bool:
        """Delete a memory entry"""
        with self._lock:
            deleted = False

            if memory_id in self._short_term:
                del self._short_term[memory_id]
                deleted = True
            elif memory_id in self._long_term:
                del self._long_term[memory_id]
                deleted = True

            if deleted and self.persist_path:
                conn = sqlite3.connect(self.persist_path)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM memory WHERE id = ?", (memory_id,))
                conn.commit()
                conn.close()

            return deleted

    def clear_short_term(self):
        """Clear all short-term memory"""
        with self._lock:
            self._short_term.clear()

            if self.persist_path:
                conn = sqlite3.connect(self.persist_path)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM memory WHERE memory_type = ?",
                             (MemoryType.SHORT_TERM.value,))
                conn.commit()
                conn.close()

    def get_task_context(self, task_id: str) -> Dict[str, Any]:
        """Get all memory context related to a task"""
        entries = self.query(task_id=task_id)
        return {
            "task_id": task_id,
            "entries": [asdict(e) for e in entries],
            "count": len(entries)
        }

    def get_agent_history(self, agent_id: str) -> List[MemoryEntry]:
        """Get historical decisions and actions by an agent"""
        return self.query(agent_id=agent_id)

    def export_to_json(self) -> Dict[str, Any]:
        """Export all memory to JSON format"""
        with self._lock:
            return {
                "short_term": [asdict(e) for e in self._short_term.values()],
                "long_term": [asdict(e) for e in self._long_term.values()],
                "exported_at": datetime.utcnow().isoformat()
            }

    def get_stats(self) -> Dict[str, Any]:
        """Get memory statistics"""
        with self._lock:
            return {
                "short_term_count": len(self._short_term),
                "long_term_count": len(self._long_term),
                "total_count": len(self._short_term) + len(self._long_term),
                "approved_count": sum(
                    1 for e in list(self._short_term.values()) + list(self._long_term.values())
                    if e.approved_by_human
                )
            }
