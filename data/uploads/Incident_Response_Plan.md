# Incident Response Plan

## Company: My Company
## Version: 3.1
## Classification: Internal Use Only
## Last Updated: March 2026

## 1. Purpose
This document establishes procedures for detecting, responding to, and recovering from security incidents that threaten the confidentiality, integrity, or availability of My Company information systems.

## 2. Incident Classification

### Level 1 - Critical (Response Time: 15 minutes)
- Data breach involving customer PII
- Ransomware attack on production systems
- Complete system compromise
- Unauthorized access to financial systems

### Level 2 - High (Response Time: 1 hour)
- Malware infection on multiple endpoints
- Unauthorized access attempt detected
- Denial of service attack
- Insider threat confirmed

### Level 3 - Medium (Response Time: 4 hours)
- Policy violations detected
- Suspicious activity in logs
- Phishing attempt with potential compromise
- Failed login attempts exceeding threshold

### Level 4 - Low (Response Time: 24 hours)
- Individual malware detection
- Minor policy deviation
- Failed security scan

## 3. Response Team Structure

### Incident Commander
- Role: CISO or delegate
- Responsibilities: Overall incident coordination, decision making, stakeholder communication

### Technical Lead
- Role: Senior Security Engineer
- Responsibilities: Technical investigation, containment, eradication

### Communications Lead
- Role: VP Communications
- Responsibilities: Internal/external communications, media liaison

### Legal Representative
- Role: General Counsel
- Responsibilities: Legal assessment, regulatory notifications, evidence preservation

### Executive Sponsor
- Role: CTO or CEO (Level 1 only)
- Responsibilities: Executive decisions, resource allocation

## 4. Response Procedures

### 4.1 Detection and Identification
- Monitor SIEM alerts 24/7
- Review endpoint detection platform alerts
- Analyze network traffic anomalies
- Document all alerts in incident management system

### 4.2 Containment
- Isolate affected systems immediately
- Preserve evidence for forensic analysis
- Block malicious IPs/domains
- Disable compromised accounts
- Document all containment actions

### 4.3 Eradication
- Remove malware and malicious artifacts
- Patch exploited vulnerabilities
- Reset compromised credentials
- Verify system integrity
- Scan for indicators of compromise

### 4.4 Recovery
- Restore systems from clean backups
- Verify data integrity post-restore
- Implement additional monitoring
- Gradually restore services
- Document recovery actions

### 4.5 Lessons Learned
- Conduct post-incident review within 14 days
- Document root cause analysis
- Identify improvement opportunities
- Update procedures as needed
- Share anonymized lessons with team

## 5. Notification Requirements

### Internal Notifications
- Level 1: CISO, CTO, CEO within 30 minutes
- Level 2: CISO, IT Director within 2 hours
- Level 3: Security team within 8 hours
- Level 4: Log in incident management system

### External Notifications
- Regulatory bodies: Within 72 hours (GDPR, HIPAA)
- Affected customers: As required by law
- Law enforcement: At discretion of Legal
- Insurance provider: Within 24 hours (if applicable)

## 6. Communication Templates

### Internal Alert Template
```
SECURITY INCIDENT ALERT
Level: [CRITICAL/HIGH/MEDIUM/LOW]
Time Detected: [TIMESTAMP]
Systems Affected: [SYSTEMS]
Current Status: [INVESTIGATING/CONTAINED/RESOLVED]
Next Update: [TIME]
```

### Customer Notification Template
```
Dear [CUSTOMER],
We are writing to inform you of a security incident that may affect your data...
[Details per legal requirements]
```

## 7. Evidence Handling
- All evidence must be documented with chain of custody
- Forensic images created before remediation
- Evidence stored in secure, access-controlled location
- Retention period: 7 years or as required by law

## 8. Testing and Maintenance
- Tabletop exercises conducted quarterly
- Full incident simulation annually
- Plan reviewed and updated annually
- Contact list verified monthly

## 9. Metrics and Reporting
- Mean Time to Detect (MTTD)
- Mean Time to Respond (MTTR)
- Mean Time to Resolve (MTTR)
- Incident volume by category and severity
- Monthly reports to executive leadership

---

Approved by: CISO
Effective Date: January 2026
Review Date: January 2027
