"""
Database Agent - PostgreSQL specialist
"""

from typing import Any, Dict, List


class DatabaseAgent:
    """
    Database Agent

    Handles normalization, indexes, EXPLAIN ANALYZE, table designs,
    and migration generation for PostgreSQL.
    """

    def __init__(self):
        self.optimization_rules = self._load_optimization_rules()

    def _load_optimization_rules(self) -> List[Dict[str, str]]:
        """Load database optimization rules"""
        return [
            {
                "name": "Missing Index",
                "description": "Column used in WHERE/JOIN without index",
                "fix": "CREATE INDEX CONCURRENTLY"
            },
            {
                "name": "Sequential Scan",
                "description": "Full table scan on large table",
                "fix": "Add appropriate index or partition table"
            },
            {
                "name": "N+1 Query",
                "description": "Multiple queries instead of JOIN",
                "fix": "Use JOIN or batch queries"
            },
            {
                "name": "Over-indexing",
                "description": "Too many indexes slowing writes",
                "fix": "Remove unused indexes"
            }
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a database analysis task"""
        result = {
            "agent": "database",
            "task": task_description,
            "analysis": {},
            "recommendations": [],
            "risks": [],
            "patches": [],
            "migrations": []
        }

        if "normaliza" in task_description.lower():
            result["analysis"]["normalization"] = self._analyze_normalization()

        if "índice" in task_description.lower() or "index" in task_description.lower():
            result["analysis"]["indexes"] = self._analyze_indexes()

        if "query" in task_description.lower() or "consulta" in task_description.lower():
            result["analysis"]["query_optimization"] = self._analyze_queries()

        result["recommendations"] = self._generate_recommendations()
        result["migrations"] = self._generate_migrations()
        result["risks"] = self._assess_risks()

        return result

    def _analyze_normalization(self) -> Dict[str, Any]:
        """Analyze database normalization"""
        return {
            "forms": {
                "1NF": {
                    "description": "Atomic values, no repeating groups",
                    "checks": [
                        "Each column contains atomic values",
                        "No repeating groups",
                        "Each row is unique"
                    ]
                },
                "2NF": {
                    "description": "1NF + no partial dependencies",
                    "checks": [
                        "In 1NF",
                        "All non-key columns depend on entire primary key"
                    ]
                },
                "3NF": {
                    "description": "2NF + no transitive dependencies",
                    "checks": [
                        "In 2NF",
                        "No transitive dependencies"
                    ]
                }
            },
            "recommendations": [
                "Denormalize for read-heavy workloads",
                "Use JSONB for flexible schemas",
                "Consider partitioning for large tables"
            ]
        }

    def _analyze_indexes(self) -> Dict[str, Any]:
        """Analyze index strategy"""
        return {
            "index_types": {
                "B-tree": "Default, good for equality and range queries",
                "Hash": "Fast equality only",
                "GiST": "Geometric data, full-text search",
                "GIN": "Arrays, JSONB, full-text search",
                "BRIN": "Large tables with sorted data"
            },
            "best_practices": [
                "Index columns used in WHERE, JOIN, ORDER BY",
                "Use partial indexes for filtered queries",
                "Consider composite indexes for multi-column conditions",
                "Monitor index usage with pg_stat_user_indexes",
                "Use CONCURRENTLY for production index creation"
            ],
            "example_queries": {
                "find_unused": """
                    SELECT schemaname, tablename, indexname, idx_scan
                    FROM pg_stat_user_indexes
                    WHERE idx_scan = 0
                    ORDER BY schemaname, tablename;
                """,
                "find_missing": """
                    SELECT relname, seq_scan, idx_scan,
                           seq_scan - idx_scan AS too_many_seqs,
                           pg_size_pretty(pg_relation_size(relid))
                    FROM pg_stat_user_tables
                    WHERE seq_scan - idx_scan > 0
                    ORDER BY too_many_seqs DESC;
                """
            }
        }

    def _analyze_queries(self) -> Dict[str, Any]:
        """Analyze query optimization"""
        return {
            "explain_analyze": {
                "usage": "EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) SELECT ...",
                "key_metrics": [
                    "Actual time vs Planning time",
                    "Rows estimated vs actual",
                    "Buffers read (shared hit/read)",
                    "Loops count"
                ]
            },
            "common_issues": [
                {
                    "issue": "Sequential Scan on large table",
                    "solution": "Add appropriate index"
                },
                {
                    "issue": "Nested Loop with high rows",
                    "solution": "Ensure inner table has index"
                },
                {
                    "issue": "Hash Join spilling to disk",
                    "solution": "Increase work_mem"
                },
                {
                    "issue": "Sort spilling to disk",
                    "solution": "Add index or increase work_mem"
                }
            ],
            "optimization_tips": [
                "Use CTEs for readability, not performance",
                "Prefer EXISTS over IN for subqueries",
                "Use LIMIT with ORDER BY for pagination",
                "Avoid SELECT * - specify columns",
                "Use prepared statements for repeated queries"
            ]
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate database recommendations"""
        return [
            "Enable pg_stat_statements for query analysis",
            "Set up regular VACUUM and ANALYZE",
            "Configure connection pooling with PgBouncer",
            "Implement read replicas for scaling reads",
            "Use partitioning for tables > 100M rows",
            "Set appropriate work_mem and shared_buffers",
            "Monitor slow queries with auto_explain",
            "Use JSONB with GIN index for flexible data",
            "Implement proper backup strategy with pg_dump/pg_basebackup",
            "Consider TimescaleDB for time-series data"
        ]

    def _generate_migrations(self) -> List[Dict[str, str]]:
        """Generate example migrations"""
        return [
            {
                "name": "create_users_table",
                "up": """
CREATE TABLE users (
    id BIGSERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);
""",
                "down": "DROP TABLE IF EXISTS users;"
            },
            {
                "name": "add_audit_columns",
                "up": """
ALTER TABLE users
ADD COLUMN created_by BIGINT REFERENCES users(id),
ADD COLUMN updated_by BIGINT REFERENCES users(id);

CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();
""",
                "down": """
DROP TRIGGER IF EXISTS users_updated_at ON users;
DROP FUNCTION IF EXISTS update_updated_at;
ALTER TABLE users DROP COLUMN created_by, DROP COLUMN updated_by;
"""
            },
            {
                "name": "create_partitioned_events",
                "up": """
CREATE TABLE events (
    id BIGSERIAL,
    event_type VARCHAR(100) NOT NULL,
    payload JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (id, created_at)
) PARTITION BY RANGE (created_at);

CREATE TABLE events_2024_q1 PARTITION OF events
    FOR VALUES FROM ('2024-01-01') TO ('2024-04-01');
CREATE TABLE events_2024_q2 PARTITION OF events
    FOR VALUES FROM ('2024-04-01') TO ('2024-07-01');

CREATE INDEX idx_events_type_created ON events(event_type, created_at);
CREATE INDEX idx_events_payload ON events USING GIN(payload);
""",
                "down": "DROP TABLE IF EXISTS events CASCADE;"
            }
        ]

    def _assess_risks(self) -> List[Dict[str, str]]:
        """Assess database risks"""
        return [
            {
                "risk": "Missing backups",
                "impact": "Data loss on failure",
                "severity": "critical",
                "mitigation": "Implement automated backup with retention"
            },
            {
                "risk": "No connection pooling",
                "impact": "Connection exhaustion under load",
                "severity": "high",
                "mitigation": "Configure PgBouncer or similar"
            },
            {
                "risk": "Unmonitored slow queries",
                "impact": "Performance degradation",
                "severity": "medium",
                "mitigation": "Enable pg_stat_statements and alerting"
            },
            {
                "risk": "Missing VACUUM configuration",
                "impact": "Table bloat and degraded performance",
                "severity": "medium",
                "mitigation": "Configure autovacuum appropriately"
            }
        ]

    def generate_explain_report(self, query: str) -> Dict[str, Any]:
        """Generate EXPLAIN ANALYZE report template"""
        return {
            "query": query,
            "analyze_command": f"EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)\n{query}",
            "expected_output_sections": [
                "Query plan tree",
                "Actual time per node",
                "Rows returned vs estimated",
                "Buffer usage",
                "Total execution time"
            ],
            "optimization_checklist": [
                "Check for sequential scans on large tables",
                "Verify index usage",
                "Look for nested loops with high row counts",
                "Check for sorts/hashes spilling to disk",
                "Compare estimated vs actual rows"
            ]
        }

    def suggest_indexes(self, table_info: Dict[str, Any]) -> List[Dict[str, str]]:
        """Suggest indexes based on table info"""
        suggestions = []

        # Primary key index (automatic)
        suggestions.append({
            "type": "primary_key",
            "columns": ["id"],
            "note": "Automatic with PRIMARY KEY"
        })

        # Foreign key indexes
        if "foreign_keys" in table_info:
            for fk in table_info["foreign_keys"]:
                suggestions.append({
                    "type": "foreign_key",
                    "columns": [fk["column"]],
                    "sql": f"CREATE INDEX idx_{table_info['name']}_{fk['column']} ON {table_info['name']}({fk['column']})"
                })

        # Timestamp indexes for queries
        if "timestamps" in table_info:
            for ts in table_info["timestamps"]:
                suggestions.append({
                    "type": "timestamp",
                    "columns": [ts],
                    "sql": f"CREATE INDEX idx_{table_info['name']}_{ts} ON {table_info['name']}({ts})"
                })

        return suggestions
