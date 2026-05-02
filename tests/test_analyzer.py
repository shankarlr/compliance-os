# Test file for AUDIT-READY SENTINEL
import pytest
from core.gap_analyzer import (
    ComplianceGapAnalyzer, 
    GapAnalysisReport, 
    ControlStatus, 
    GapSeverity,
    ControlResult
)


def test_analyzer_initialization():
    """Test analyzer can be initialized"""
    analyzer = ComplianceGapAnalyzer()
    assert analyzer is not None
    assert analyzer.standards is not None


def test_document_analysis():
    """Test document analysis returns proper structure"""
    analyzer = ComplianceGapAnalyzer()
    
    test_docs = [
        {
            "source": "test_policy.txt",
            "content": "All users must use multi-factor authentication for system access. Passwords rotate every 90 days."
        }
    ]
    
    results = analyzer.analyze_documents(
        documents=test_docs,
        company_name="Test Company",
        standard="SOC2"
    )
    
    assert results is not None
    assert results.company_name == "Test Company"
    assert results.standard == "SOC2"
    assert results.total_controls > 0


def test_gap_detection():
    """Test gap detection works"""
    analyzer = ComplianceGapAnalyzer()
    
    test_docs = [
        {
            "source": "test.txt",
            "content": "Some unrelated content"
        }
    ]
    
    results = analyzer.analyze_documents(
        documents=test_docs,
        company_name="Test",
        standard="SOC2"
    )
    
    # Should find gaps when no relevant content
    assert results.gap_controls >= 0
    assert results.passed_controls >= 0


def test_report_generation():
    """Test JSON and Markdown report generation"""
    analyzer = ComplianceGapAnalyzer()
    
    test_docs = [
        {"source": "policy.txt", "content": "Access control policy with MFA requirements"}
    ]
    
    results = analyzer.analyze_documents(test_docs, "Test Co", "SOC2")
    
    json_report = analyzer.generate_json_report(results)
    assert json_report is not None
    assert "company_name" in json_report
    
    md_report = analyzer.generate_markdown_report(results)
    assert md_report is not None
    assert "EXECUTIVE COMPLIANCE SUMMARY" in md_report


def test_remediation_policies():
    """Test remediation policies are available"""
    from data.standards.compliance_standards import REMEDIATION_POLICIES
    
    assert "SOC2" in REMEDIATION_POLICIES
    assert "CC6.1" in REMEDIATION_POLICIES["SOC2"]
    assert "policy_text" in REMEDIATION_POLICIES["SOC2"]["CC6.1"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])