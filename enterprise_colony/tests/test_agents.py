"""
Tests for Specialized Agents
"""

import pytest
from enterprise_colony.agents.security_agent import SecurityAgent
from enterprise_colony.agents.qa_agent import QAAgent
from enterprise_colony.agents.architect_agent import ArchitectAgent


def test_security_agent():
    """Test security agent"""
    agent = SecurityAgent()
    result = agent.process("Check API security")

    assert result["agent"] == "security"
    assert "vulnerabilities" in result
    assert "recommendations" in result


def test_qa_agent():
    """Test QA agent"""
    agent = QAAgent()
    result = agent.process("Evaluate test coverage")

    assert result["agent"] == "qa"
    assert "coverage_analysis" in result
    assert "test_strategy" in result


def test_architect_agent():
    """Test architect agent"""
    agent = ArchitectAgent()
    result = agent.process("Design microservices architecture")

    assert result["agent"] == "architect"
    assert "patterns" in result
    assert "recommendations" in result


def test_security_agent_owasp_analysis():
    """Test OWASP analysis"""
    agent = SecurityAgent()
    result = agent.process("Check authentication security")

    owasp_analysis = result.get("owasp_analysis", [])
    assert len(owasp_analysis) > 0


def test_qa_agent_test_cases():
    """Test test case generation"""
    agent = QAAgent()
    result = agent.process("Generate tests for user API")

    test_cases = result.get("test_cases", [])
    assert len(test_cases) > 0
    assert any(tc["type"] == "unit" for tc in test_cases)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
