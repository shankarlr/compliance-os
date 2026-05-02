"""AI-Powered Gap Analysis Engine"""
import json
import re
import os
import sys
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from data.standards.compliance_standards import (
        COMPLIANCE_STANDARDS, REMEDIATION_POLICIES, GAP_CATEGORIES
    )
except ImportError:
    from compliance_os.data.standards.compliance_standards import (
        COMPLIANCE_STANDARDS, REMEDIATION_POLICIES, GAP_CATEGORIES
    )


class GapSeverity(Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class ControlStatus(Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    GAP = "GAP"
    UNKNOWN = "UNKNOWN"


@dataclass
class ControlResult:
    control_id: str
    control_name: str
    standard: str
    status: ControlStatus
    severity: Optional[GapSeverity] = None
    evidence_found: List[str] = field(default_factory=list)
    gap_description: Optional[str] = None
    remediation_policy: Optional[str] = None
    compliance_score: float = 0.0


@dataclass
class GapAnalysisReport:
    company_name: str
    standard: str
    total_controls: int
    passed_controls: int
    failed_controls: int
    gap_controls: int
    overall_score: float
    top_risks: List[str]
    critical_gaps: List[ControlResult]
    passed_controls_list: List[ControlResult]
    failed_controls_list: List[ControlResult]
    gap_controls_list: List[ControlResult]
    remediation_plan: List[Dict]
    executive_summary: str
    audit_path: List[str]
    generated_at: str
    documents_analyzed: List[str]


class ComplianceGapAnalyzer:
    """AI Engine for Compliance Gap Analysis"""
    
    def __init__(self, groq_api_key: Optional[str] = None):
        self.groq_api_key = groq_api_key
        self.standards = COMPLIANCE_STANDARDS
        self.remediation_policies = REMEDIATION_POLICIES
        
    def analyze_documents(self, documents: List[Dict[str, Any]], 
                          company_name: str, standard: str) -> GapAnalysisReport:
        """Main analysis method - compares documents against compliance standard"""
        
        if standard not in self.standards:
            raise ValueError(f"Unsupported standard: {standard}")
        
        standard_config = self.standards[standard]
        controls = standard_config["controls"]
        
        results = []
        passed = []
        failed = []
        gaps = []
        
        # Analyze each control against provided documents
        for control in controls:
            result = self._analyze_control(control, documents, standard)
            results.append(result)
            
            if result.status == ControlStatus.PASS:
                passed.append(result)
            elif result.status == ControlStatus.FAIL:
                failed.append(result)
            elif result.status == ControlStatus.GAP:
                gaps.append(result)
        
        # Calculate overall score (weighted: PASS=100%, FAIL=partial credit, GAP=0%)
        total = len(controls)
        passed_count = len(passed)
        
        if total > 0:
            # Calculate weighted score based on all results
            total_score = 0
            for result in results:
                if result.status == ControlStatus.PASS:
                    total_score += 100
                elif result.status == ControlStatus.FAIL:
                    # Give partial credit based on confidence score
                    total_score += min(result.compliance_score, 60)
                else:  # GAP
                    total_score += 0
            overall_score = total_score / total
        else:
            overall_score = 0
        
        # Identify top risks (critical and high severity gaps)
        top_risks = self._identify_top_risks(gaps + failed)
        
        # Generate audit path
        audit_path = self._generate_audit_path(gaps + failed)
        
        # Generate executive summary
        exec_summary = self._generate_executive_summary(
            company_name, standard, overall_score, len(gaps), len(failed)
        )
        
        # Build remediation plan
        remediation_plan = self._build_remediation_plan(gaps + failed, standard)
        
        return GapAnalysisReport(
            company_name=company_name,
            standard=standard,
            total_controls=total,
            passed_controls=passed_count,
            failed_controls=len(failed),
            gap_controls=len(gaps),
            overall_score=round(overall_score, 1),
            top_risks=top_risks,
            critical_gaps=gaps[:5],
            passed_controls_list=passed,
            failed_controls_list=failed,
            gap_controls_list=gaps,
            remediation_plan=remediation_plan,
            executive_summary=exec_summary,
            audit_path=audit_path,
            generated_at=datetime.now().isoformat(),
            documents_analyzed=[d.get("source", "Unknown") for d in documents]
        )
    
    def _analyze_control(self, control: Dict, documents: List[Dict], 
                        standard: str) -> ControlResult:
        """Analyze a single control against documents"""
        
        control_id = control["id"]
        control_name = control["name"]
        required_evidence = control.get("evidence_required", [])
        
        # Get relevant keywords for this control
        keywords = self._get_control_keywords(control)
        
        # Search documents for evidence
        found_evidence = []
        doc_scores = []
        
        for doc in documents:
            doc_text = doc.get("content", "").lower()
            doc_source = doc.get("source", "Unknown")
            
            # Count keyword matches
            matches = sum(1 for kw in keywords if kw.lower() in doc_text)
            
            if matches >= 2:  # Require at least 2 keyword matches
                # Score based on matches relative to keywords
                doc_score = min(matches / max(len(keywords) * 0.3, 5), 1.0)
                doc_scores.append(doc_score)
                found_evidence.append(doc_source)
        
        # Calculate overall confidence
        if len(doc_scores) > 0:
            # Boost score if multiple documents provide evidence
            multi_doc_bonus = min(len(doc_scores) * 0.1, 0.3)
            avg_confidence = sum(doc_scores) / len(doc_scores)
            final_confidence = min(avg_confidence + multi_doc_bonus, 1.0)
        else:
            final_confidence = 0.0
        
        # Determine status (threshold lowered to 0.25 for PASS)
        if final_confidence == 0:
            status = ControlStatus.GAP
            severity = GapSeverity.CRITICAL
            gap_desc = f"No evidence found. Required: {', '.join(required_evidence[:3])}"
            remediation = self._get_remediation_policy(control_id, standard)
        elif final_confidence >= 0.25:
            status = ControlStatus.PASS
            severity = None
            gap_desc = None
            remediation = None
        else:
            status = ControlStatus.FAIL
            severity = GapSeverity.HIGH if final_confidence >= 0.15 else GapSeverity.MEDIUM
            gap_desc = f"Partial evidence from {len(found_evidence)} document(s)"
            remediation = self._get_remediation_policy(control_id, standard)
        
        return ControlResult(
            control_id=control_id,
            control_name=control_name,
            standard=standard,
            status=status,
            severity=severity,
            evidence_found=found_evidence[:3],  # Limit to top 3 sources
            gap_description=gap_desc,
            remediation_policy=remediation,
            compliance_score=round(final_confidence * 100, 1)
        )
    
    def _get_control_keywords(self, control: Dict) -> List[str]:
        """Extract relevant keywords for control analysis"""
        keywords = set()
        
        # Control ID (exact match)
        keywords.add(control["id"].lower())
        
        # Control name words (filter short/common words)
        skip_words = {"the", "and", "for", "with", "from", "that", "this", "are", "was"}
        for word in control["name"].lower().split():
            if len(word) > 2 and word not in skip_words:
                keywords.add(word)
        
        # Evidence-based keywords mapping per control type
        control_keywords_map = {
            # SOC2 Controls
            "CC1.1": ["code of conduct", "integrity", "ethics", "board", "governance", "compliance"],
            "CC2.1": ["communication", "information", "internal", "meeting", "report"],
            "CC3.1": ["risk", "assessment", "analysis", "threat", "vulnerability", "register"],
            "CC4.1": ["monitoring", "audit", "review", "evaluation", "checklist"],
            "CC5.1": ["control", "activity", "procedure", "sop", "workflow", "approval"],
            "CC6.1": ["access", "authentication", "authorization", "mfa", "password", "user id"],
            "CC6.6": ["mfa", "multi-factor", "vpn", "network security", "password", "remote"],
            "CC7.1": ["system operations", "monitoring", "alert", "detection", "configuration"],
            "CC7.2": ["vulnerability", "scan", "patch", "penetration test", "pen test", "remediation"],
            "CC8.1": ["change management", "change request", "deployment", "rollback", "testing"],
            "CC9.1": ["incident", "response", "breach", "notification", "escalation", "recovery"],
            
            # HIPAA Controls
            "164.308(a)(1)": ["risk analysis", "risk management", "sanction", "audit"],
            "164.308(a)(3)": ["workforce", "authorization", "clearance", "termination"],
            "164.308(a)(4)": ["access management", "authorization", "ephi"],
            "164.308(a)(5)": ["training", "awareness", "phishing", "security reminder"],
            "164.308(a)(6)": ["incident", "breach", "response", "reporting"],
            "164.308(a)(7)": ["backup", "disaster recovery", "contingency", "business continuity"],
            "164.308(a)(8)": ["evaluation", "assessment", "audit", "review"],
            "164.310(a)(1)": ["facility", "physical", "access control", "badge", "entry"],
            "164.310(d)(1)": ["media", "disposal", "destruction", "removable", "sanitization"],
            "164.312(a)(1)": ["access control", "user identification", "encryption", "logoff"],
            "164.312(b)": ["audit", "logging", "monitoring", "siem"],
            "164.312(c)(1)": ["integrity", "checksum", "validation", "authentication"],
            "164.312(e)(1)": ["transmission", "encryption", "tls", "ssl", "vpn"],
            
            # ISO27001 Controls
            "A.5.1": ["policy", "security policy", "information security", "framework"],
            "A.5.2": ["organization", "roles", "responsibilities", "committee"],
            "A.5.3": ["human resource", "employment", "background check", "screening"],
            "A.5.4": ["asset", "inventory", "classification", "labeling"],
            "A.5.5": ["access control", "user registration", "privilege", "least privilege"],
            "A.5.6": ["cryptography", "encryption", "key management", "cipher"],
            "A.5.7": ["physical", "facility", "secure area", "equipment"],
            "A.5.8": ["operations", "operating procedures", "malware", "capacity"],
            "A.5.9": ["network", "firewall", "segmentation", "network security"],
            "A.5.10": ["development", "acquisition", "secure development", "sdlc"],
            "A.5.11": ["supplier", "vendor", "third party", "contract"],
            "A.5.12": ["incident", "response", "management", "reporting"],
            "A.5.13": ["business continuity", "disaster recovery", "continuity", "bc plan"],
            "A.5.14": ["compliance", "legal", "regulation", "audit"],
        }
        
        # Add specific keywords for this control
        if control["id"] in control_keywords_map:
            keywords.update(control_keywords_map[control["id"]])
        
        # Add evidence-related keywords
        for evidence in control.get("evidence_required", []):
            keywords.add(evidence.lower())
        
        return list(keywords)
    
    def _get_remediation_policy(self, control_id: str, standard: str) -> Optional[str]:
        """Get remediation policy text for a control"""
        if standard in self.remediation_policies:
            if control_id in self.remediation_policies[standard]:
                return self.remediation_policies[standard][control_id]["policy_text"]
        return None
    
    def _identify_top_risks(self, failed_controls: List[ControlResult]) -> List[str]:
        """Identify top 3 risks from failed/gap controls"""
        # Sort by severity
        severity_order = {GapSeverity.CRITICAL: 0, GapSeverity.HIGH: 1, 
                        GapSeverity.MEDIUM: 2, GapSeverity.LOW: 3}
        
        sorted_controls = sorted(
            failed_controls,
            key=lambda x: severity_order.get(x.severity if x.severity else GapSeverity.LOW, 3)
        )
        
        risks = []
        for control in sorted_controls[:3]:
            risks.append(f"{control.control_id}: {control.control_name}")
        
        return risks
    
    def _generate_audit_path(self, failed_controls: List[ControlResult]) -> List[str]:
        """Generate next 3 steps to certification"""
        path = []
        
        critical_count = sum(1 for c in failed_controls 
                           if c.severity == GapSeverity.CRITICAL)
        
        if critical_count > 0:
            path.append(f"1. Remediate {critical_count} CRITICAL gaps (highest priority)")
        
        # Check for specific common gaps
        control_ids = [c.control_id for c in failed_controls]
        
        if any("access" in c.lower() or "6.1" in c for c in control_ids):
            path.append("2. Implement/access upgrade Access Control Policy")
        
        if any("vuln" in c.lower() or "7.2" in c for c in control_ids):
            path.append("3. Establish vulnerability scanning program")
        
        if any("incident" in c.lower() or "9.1" in c for c in control_ids):
            path.append("4. Develop Incident Response Plan and procedures")
        
        if len(path) < 3:
            path.append("2. Conduct risk assessment and gap analysis")
            path.append("3. Engage external auditor for readiness assessment")
        
        return path[:3]
    
    def _generate_executive_summary(self, company_name: str, standard: str, 
                                    score: float, gaps: int, fails: int) -> str:
        """Generate executive summary"""
        
        if score >= 80:
            readiness = "Audit Ready"
            action = "Minor gaps to address before certification"
        elif score >= 60:
            readiness = "Progressing"
            action = "Significant work required to achieve compliance"
        elif score >= 40:
            readiness = "Early Stage"
            action = "Major gaps require immediate attention"
        else:
            readiness = "Initial Phase"
            action = "Comprehensive security program development needed"
        
        summary = f"""
{company_name} Compliance Gap Analysis - {standard}

Overall Readiness: {score:.1f}% - {readiness}

Key Findings:
- {gaps} critical gaps identified (controls completely missing)
- {fails} failed controls (existing but deficient)
- Overall compliance posture requires {action}

The assessment identified {gaps + fails} areas requiring remediation out of {len(self.standards[standard]['controls'])} total controls. 
Priority should be given to CRITICAL gaps which represent complete absence of required controls.
"""
        return summary.strip()
    
    def _build_remediation_plan(self, failed_controls: List[ControlResult], 
                               standard: str) -> List[Dict]:
        """Build prioritized remediation plan"""
        severity_order = {GapSeverity.CRITICAL: 0, GapSeverity.HIGH: 1, 
                        GapSeverity.MEDIUM: 2, GapSeverity.LOW: 3}
        
        sorted_controls = sorted(
            failed_controls,
            key=lambda x: severity_order.get(x.severity if x.severity else GapSeverity.LOW, 3)
        )
        
        plan = []
        for i, control in enumerate(sorted_controls, 1):
            plan.append({
                "priority": i,
                "control_id": control.control_id,
                "control_name": control.control_name,
                "severity": control.severity.value if control.severity else "UNKNOWN",
                "description": control.gap_description or "Control requires strengthening",
                "remediation": control.remediation_policy[:200] + "..." if control.remediation_policy else "Policy development required",
                "estimated_effort": self._estimate_effort(control)
            })
        
        return plan
    
    def _estimate_effort(self, control: ControlResult) -> str:
        """Estimate effort for remediation"""
        if control.severity == GapSeverity.CRITICAL:
            return "High - Requires immediate action"
        elif control.severity == GapSeverity.HIGH:
            return "Medium-High - Within 30 days"
        elif control.severity == GapSeverity.MEDIUM:
            return "Medium - Within 60 days"
        else:
            return "Low - Within 90 days"
    
    def generate_json_report(self, report: GapAnalysisReport) -> str:
        """Export report as JSON"""
        return json.dumps({
            "company_name": report.company_name,
            "standard": report.standard,
            "total_controls": report.total_controls,
            "passed_controls": report.passed_controls,
            "failed_controls": report.failed_controls,
            "gap_controls": report.gap_controls,
            "overall_score": report.overall_score,
            "top_risks": report.top_risks,
            "critical_gaps": [
                {
                    "control_id": c.control_id,
                    "control_name": c.control_name,
                    "severity": c.severity.value if c.severity else None,
                    "remediation": c.remediation_policy
                }
                for c in report.critical_gaps
            ],
            "remediation_plan": report.remediation_plan,
            "executive_summary": report.executive_summary,
            "audit_path": report.audit_path,
            "generated_at": report.generated_at,
            "documents_analyzed": report.documents_analyzed
        }, indent=2)
    
    def generate_markdown_report(self, report: GapAnalysisReport) -> str:
        """Export report as Markdown for board presentation"""
        md = f"""# 🛡️ EXECUTIVE COMPLIANCE SUMMARY

**Company:** {report.company_name}  
**Standard:** {report.standard}  
**Assessment Date:** {report.generated_at}

---

## Overall Readiness: {report.overall_score}%

### Top 3 Risks (Highest Priority Failures)
"""
        for i, risk in enumerate(report.top_risks, 1):
            md += f"{i}. **{risk}**\n"
        
        md += f"""
### Audit Path (Next Steps to Certification)
"""
        for i, step in enumerate(report.audit_path, 1):
            md += f"{i}. {step}\n"
        
        md += f"""
---

## 📋 DETAILED CONTROL MAPPING

| Control ID | Control Name | Status | Evidence Found |
|------------|--------------|--------|----------------|
"""
        for control in report.passed_controls_list:
            md += f"| {control.control_id} | {control.control_name} | ✅ PASS | {', '.join(control.evidence_found) if control.evidence_found else 'N/A'} |\n"
        
        for control in report.failed_controls_list:
            md += f"| {control.control_id} | {control.control_name} | ⚠️ FAIL | {', '.join(control.evidence_found) if control.evidence_found else 'None'} |\n"
        
        for control in report.gap_controls_list:
            md += f"| {control.control_id} | {control.control_name} | ❌ GAP | No evidence found |\n"
        
        md += f"""
---

## 🛠️ REMEDIATION TOOLKIT (COPY-PASTE)

"""
        critical_gaps = report.gap_controls_list[:5]
        for gap in critical_gaps:
            if gap.remediation_policy:
                md += f"""### Missing Policy: {gap.control_id} - {gap.control_name}

{gap.remediation_policy}

---

"""
        
        md += f"""
---

## 📊 Statistics

- **Total Controls:** {report.total_controls}
- **Passed:** {report.passed_controls} ({report.passed_controls/report.total_controls*100:.1f}%)
- **Failed:** {report.failed_controls} ({report.failed_controls/report.total_controls*100:.1f}%)
- **Gaps:** {report.gap_controls} ({report.gap_controls/report.total_controls*100:.1f}%)
- **Documents Analyzed:** {', '.join(report.documents_analyzed)}

---

*Report generated by AUDIT-READY SENTINEL*
"""
        return md


def create_analyzer(groq_api_key: Optional[str] = None) -> ComplianceGapAnalyzer:
    """Factory function to create analyzer"""
    return ComplianceGapAnalyzer(groq_api_key=groq_api_key)