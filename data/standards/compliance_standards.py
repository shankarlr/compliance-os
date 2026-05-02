"""Compliance Standards Database - Pre-defined controls for SOC2, HIPAA, ISO27001"""

COMPLIANCE_STANDARDS = {
    "SOC2": {
        "full_name": "SOC 2 Type II",
        "description": "Service Organization Control 2 - Trust Services Criteria",
        "year": "2023",
        "controls": [
            {
                "id": "CC1.1",
                "name": "Control Environment",
                "category": "Common Criteria",
                "requirement": "The entity demonstrates a commitment to integrity and ethical values.",
                "criteria": [
                    "Board oversight of internal control",
                    "Management philosophy and operating style",
                    "Organizational structure and reporting lines",
                    "HR policies and practices"
                ],
                "evidence_required": ["Code of Conduct", "Org Chart", "HR Manual", "Board Minutes"]
            },
            {
                "id": "CC2.1",
                "name": "Communication and Information",
                "category": "Common Criteria",
                "requirement": "The entity obtains or generates and uses relevant, quality information to support the functioning of internal control.",
                "criteria": [
                    "Internal communication channels",
                    "External communication mechanisms",
                    "Information system documentation"
                ],
                "evidence_required": ["Communication Policy", "IT Documentation", "Meeting Minutes"]
            },
            {
                "id": "CC3.1",
                "name": "Risk Assessment",
                "category": "Common Criteria",
                "requirement": "The entity specifies objectives with sufficient clarity to enable the identification and assessment of risks.",
                "criteria": [
                    "Risk assessment process",
                    "Objective setting methodology",
                    "Risk identification and analysis"
                ],
                "evidence_required": ["Risk Assessment Document", "Risk Register", "Business Continuity Plan"]
            },
            {
                "id": "CC4.1",
                "name": "Monitoring Activities",
                "category": "Common Criteria",
                "requirement": "The entity selects and develops ongoing and/or separate evaluations to ascertain whether components of internal control are present and functioning.",
                "criteria": [
                    "Ongoing monitoring procedures",
                    "Separate evaluations",
                    "Deficiency identification and reporting"
                ],
                "evidence_required": ["Monitoring Procedures", "Audit Reports", "Review Checklists"]
            },
            {
                "id": "CC5.1",
                "name": "Control Activities",
                "category": "Common Criteria",
                "requirement": "The entity selects and develops control activities that contribute to the mitigation of risks.",
                "criteria": [
                    "Policies and procedures",
                    "Segregation of duties",
                    "Technical controls"
                ],
                "evidence_required": ["SOPs", "Access Control Policy", "Approval Workflows"]
            },
            {
                "id": "CC6.1",
                "name": "Logical and Physical Access Controls",
                "category": "Logical Access",
                "requirement": "The entity implements logical access security software, infrastructure, and architectures over protected information assets to protect information assets.",
                "criteria": [
                    "User identification and authentication",
                    "Role-based access",
                    "Logical access security measures"
                ],
                "evidence_required": ["Access Control Policy", "User Management Procedures", "MFA Documentation"]
            },
            {
                "id": "CC6.6",
                "name": "Logical Access Security",
                "category": "Logical Access",
                "requirement": "The entity implements logical access security measures to protect against threats from external and internal sources.",
                "criteria": [
                    "Network security controls",
                    "Endpoint protection",
                    "Multi-factor authentication"
                ],
                "evidence_required": ["MFA Policy", "Network Security Policy", "VPN Policy"]
            },
            {
                "id": "CC7.1",
                "name": "System Operations",
                "category": "System Operations",
                "requirement": "To meet its objectives, the entity uses detection and monitoring procedures to identify changes to configurations that could affect the ability to meet its security commitments.",
                "criteria": [
                    "Change management process",
                    "Configuration monitoring",
                    "Alert systems"
                ],
                "evidence_required": ["Change Management Policy", "Monitoring Tools Documentation"]
            },
            {
                "id": "CC7.2",
                "name": "Vulnerability Management",
                "category": "System Operations",
                "requirement": "The entity monitors system components and the operation of those components for anomalies that are indicative of malicious acts, natural disasters, and errors.",
                "criteria": [
                    "Vulnerability scanning",
                    "Penetration testing",
                    "Patch management"
                ],
                "evidence_required": ["Vulnerability Scan Reports", "Patch Management Policy", "Pen Test Reports"]
            },
            {
                "id": "CC8.1",
                "name": "Change Management",
                "category": "Change Management",
                "requirement": "The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements changes to infrastructure, data, software, and procedures.",
                "criteria": [
                    "Change approval process",
                    "Testing procedures",
                    "Rollback procedures"
                ],
                "evidence_required": ["Change Management Policy", "Approval Workflow", "Test Records"]
            },
            {
                "id": "CC9.1",
                "name": "Risk Mitigation",
                "category": "Risk Mitigation",
                "requirement": "The entity identifies, develops, and implements activities to mitigate those risks that are likely to adversely affect the entity's ability to meet its objectives.",
                "criteria": [
                    "Risk response strategies",
                    "Incident response",
                    "Business continuity"
                ],
                "evidence_required": ["Incident Response Plan", "BCP/DR Plan", "Risk Mitigation Strategies"]
            }
        ]
    },
    "HIPAA": {
        "full_name": "HIPAA Security Rule",
        "description": "Health Insurance Portability and Accountability Act - Security Standards for PHI",
        "year": "2020",
        "controls": [
            {
                "id": "164.308(a)(1)(i)",
                "name": "Security Management Process",
                "category": "Administrative Safeguards",
                "requirement": "Implement policies and procedures to prevent, detect, contain, and correct security violations.",
                "criteria": [
                    "Risk analysis",
                    "Risk management",
                    "Sanction policy",
                    "Information system activity review"
                ],
                "evidence_required": ["Risk Analysis", "Sanction Policy", "Audit Logs"]
            },
            {
                "id": "164.308(a)(3)(i)",
                "name": "Workforce Security",
                "category": "Administrative Safeguards",
                "requirement": "Implement policies and procedures to ensure appropriate access to ePHI.",
                "criteria": [
                    "Authorization procedures",
                    "Workforce clearance procedures",
                    "Termination procedures"
                ],
                "evidence_required": ["HR Policy", "Access Termination Procedures", "Background Check Policy"]
            },
            {
                "id": "164.308(a)(4)(i)",
                "name": "Information Access Management",
                "category": "Administrative Safeguards",
                "requirement": "Authorize access to ePHI through access authorization policies.",
                "criteria": [
                    "Access authorization policies",
                    "Access establishment and modification"
                ],
                "evidence_required": ["Access Authorization Policy", "Role Definitions"]
            },
            {
                "id": "164.308(a)(5)",
                "name": "Security Awareness and Training",
                "category": "Administrative Safeguards",
                "requirement": "Implement a security awareness and training program for all members of its workforce.",
                "criteria": [
                    "Security reminders",
                    "Protection from malicious software",
                    "Login monitoring",
                    "Password management"
                ],
                "evidence_required": ["Training Materials", "Phishing Test Records", "Security Policy"]
            },
            {
                "id": "164.308(a)(6)",
                "name": "Security Incident Procedures",
                "category": "Administrative Safeguards",
                "requirement": "Implement policies and procedures to address security incidents.",
                "criteria": [
                    "Incident identification",
                    "Response and reporting",
                    "Documentation and mitigation"
                ],
                "evidence_required": ["Incident Response Plan", "Incident Log", "Breach Notification Policy"]
            },
            {
                "id": "164.308(a)(7)",
                "name": "Contingency Plan",
                "category": "Administrative Safeguards",
                "requirement": "Establish (and implement as needed) policies and procedures for responding to an emergency or other occurrence that disrupts data processing operations.",
                "criteria": [
                    "Data backup plan",
                    "Disaster recovery plan",
                    "Emergency mode operation plan",
                    "Testing and revision procedures"
                ],
                "evidence_required": ["BCP", "DR Plan", "Backup Procedures", "Test Results"]
            },
            {
                "id": "164.308(a)(8)",
                "name": "Evaluation",
                "category": "Administrative Safeguards",
                "requirement": "Perform a periodic technical and nontechnical evaluation.",
                "criteria": [
                    "Periodic assessments",
                    "Internal audits",
                    "External audits"
                ],
                "evidence_required": ["Audit Reports", "Evaluation Reports"]
            },
            {
                "id": "164.310(a)(1)",
                "name": "Facility Access Controls",
                "category": "Physical Safeguards",
                "requirement": "Limit physical access to electronic information systems and the facility in which they are housed.",
                "criteria": [
                    "Contingency operations",
                    "Facility security plan",
                    "Access control and validation",
                    "Maintenance records"
                ],
                "evidence_required": ["Facility Security Policy", "Visitor Log", "Maintenance Records"]
            },
            {
                "id": "164.310(d)(1)",
                "name": "Device and Media Controls",
                "category": "Physical Safeguards",
                "requirement": "Implement policies and procedures to govern the receipt and removal of hardware and electronic media that contain ePHI.",
                "criteria": [
                    "Disposal policy",
                    "Media re-use policy",
                    "Accountability procedures",
                    "Data backup and storage"
                ],
                "evidence_required": ["Media Disposal Policy", "Asset Tracking", "Data Retention Policy"]
            },
            {
                "id": "164.312(a)(1)",
                "name": "Access Control",
                "category": "Technical Safeguards",
                "requirement": "Implement technical policies and procedures for electronic information systems that maintain ePHI.",
                "criteria": [
                    "Unique user identification",
                    "Emergency access procedure",
                    "Automatic logoff",
                    "Encryption and decryption"
                ],
                "evidence_required": ["Access Control Policy", "MFA Implementation", "Encryption Policy"]
            },
            {
                "id": "164.312(b)",
                "name": "Audit Controls",
                "category": "Technical Safeguards",
                "requirement": "Implement hardware, software, and/or procedural mechanisms that record and examine activity in information systems.",
                "criteria": [
                    "Audit logging",
                    "Audit report generation",
                    "Log review procedures"
                ],
                "evidence_required": ["Logging Policy", "Audit Logs", "SIEM Configuration"]
            },
            {
                "id": "164.312(c)(1)",
                "name": "Integrity Controls",
                "category": "Technical Safeguards",
                "requirement": "Implement policies and procedures to protect ePHI from improper alteration or destruction.",
                "criteria": [
                    "Data integrity mechanisms",
                    "Authentication mechanisms"
                ],
                "evidence_required": ["Data Integrity Policy", "Checksum Procedures"]
            },
            {
                "id": "164.312(e)(1)",
                "name": "Transmission Security",
                "category": "Technical Safeguards",
                "requirement": "Implement technical security measures to guard against unauthorized access to ePHI being transmitted over a network.",
                "criteria": [
                    "Integrity controls",
                    "Encryption for transmission"
                ],
                "evidence_required": ["TLS Policy", "VPN Configuration", "Data Transmission Policy"]
            }
        ]
    },
    "ISO27001": {
        "full_name": "ISO/IEC 27001:2022",
        "description": "Information Security Management System - International Standard",
        "year": "2022",
        "controls": [
            {
                "id": "A.5.1",
                "name": "Information Security Policies",
                "category": "Organizational",
                "requirement": "Policies for information security shall be defined, approved, published, and communicated.",
                "criteria": [
                    "Policy framework",
                    "Review of policies"
                ],
                "evidence_required": ["Information Security Policy", "Policy Distribution Records"]
            },
            {
                "id": "A.5.2",
                "name": "Organization of Information Security",
                "category": "Organizational",
                "requirement": "All information security responsibilities shall be defined and allocated.",
                "criteria": [
                    "Roles and responsibilities",
                    "Segregation of duties",
                    "Contact with authorities"
                ],
                "evidence_required": ["Org Chart", "Role Definitions", "Security Charter"]
            },
            {
                "id": "A.5.3",
                "name": "Human Resource Security",
                "category": "Organizational",
                "requirement": "Security responsibilities shall be applied prior to employment.",
                "criteria": [
                    "Screening process",
                    "Terms of employment",
                    "Termination responsibilities"
                ],
                "evidence_required": ["Background Check Policy", "Employment Contract", "Exit Procedure"]
            },
            {
                "id": "A.5.4",
                "name": "Asset Management",
                "category": "Organizational",
                "requirement": "Responsibility for assets shall be assigned.",
                "criteria": [
                    "Asset inventory",
                    "Asset classification",
                    "Information labeling"
                ],
                "evidence_required": ["Asset Register", "Classification Policy", "Labeling Standards"]
            },
            {
                "id": "A.5.5",
                "name": "Access Control",
                "category": "Technological",
                "requirement": "An access control policy shall be documented and implemented.",
                "criteria": [
                    "Access control policy",
                    "User registration",
                    "Privilege management"
                ],
                "evidence_required": ["Access Control Policy", "User Provisioning Process", "Privilege Matrix"]
            },
            {
                "id": "A.5.6",
                "name": "Cryptography",
                "category": "Technological",
                "requirement": "A policy on the use of cryptographic controls for protection of information shall be developed and implemented.",
                "criteria": [
                    "Cryptographic policy",
                    "Key management"
                ],
                "evidence_required": ["Cryptographic Policy", "Key Management Procedure"]
            },
            {
                "id": "A.5.7",
                "name": "Physical and Environmental Security",
                "category": "Physical",
                "requirement": "Security perimeters shall be defined and used to protect areas containing sensitive information.",
                "criteria": [
                    "Secure areas",
                    "Equipment security",
                    "Clear desk and screen"
                ],
                "evidence_required": ["Physical Security Policy", "Badge Access System", "Clean Desk Policy"]
            },
            {
                "id": "A.5.8",
                "name": "Operations Security",
                "category": "Technological",
                "requirement": "Operating procedures shall be documented and made available to all users who need them.",
                "criteria": [
                    "Change management",
                    "Capacity management",
                    "Malware protection"
                ],
                "evidence_required": ["Operating Procedures", "Change Log", "AV Policy"]
            },
            {
                "id": "A.5.9",
                "name": "Communications Security",
                "category": "Technological",
                "requirement": "Networks shall be managed and controlled to protect information in systems and applications.",
                "criteria": [
                    "Network security",
                    "Network segmentation",
                    "Network services"
                ],
                "evidence_required": ["Network Security Policy", "Firewall Rules", "VPN Policy"]
            },
            {
                "id": "A.5.10",
                "name": "System Acquisition, Development and Maintenance",
                "category": "Technological",
                "requirement": "Security requirements shall be included in requirements for new systems or enhancements.",
                "criteria": [
                    "Security requirements",
                    "Development policy",
                    "Secure development lifecycle"
                ],
                "evidence_required": ["SDLC Policy", "Security Requirements", "Code Review Process"]
            },
            {
                "id": "A.5.11",
                "name": "Supplier Relationships",
                "category": "Organizational",
                "requirement": "Information security requirements shall be agreed with each supplier.",
                "criteria": [
                    "Supplier agreements",
                    "Supplier monitoring"
                ],
                "evidence_required": ["Vendor Contracts", "Vendor Security Assessment", "SLA Requirements"]
            },
            {
                "id": "A.5.12",
                "name": "Incident Management",
                "category": "Organizational",
                "requirement": "Management responsibilities and procedures shall be established to ensure effective response to incidents.",
                "criteria": [
                    "Incident response procedures",
                    "Incident reporting",
                    "Incident escalation"
                ],
                "evidence_required": ["Incident Response Plan", "Incident Log", "Escalation Matrix"]
            },
            {
                "id": "A.5.13",
                "name": "Business Continuity Management",
                "category": "Organizational",
                "requirement": "Information security continuity shall be embedded in business continuity management systems.",
                "criteria": [
                    "BCP development",
                    "Testing and maintenance",
                    "Equipment redundancy"
                ],
                "evidence_required": ["Business Continuity Plan", "DR Plan", "Test Results"]
            },
            {
                "id": "A.5.14",
                "name": "Compliance",
                "category": "Organizational",
                "requirement": "All relevant statutory, regulatory, and contractual requirements shall be identified.",
                "criteria": [
                    "Legal compliance",
                    "Intellectual property",
                    "Data protection"
                ],
                "evidence_required": ["Compliance Register", "Privacy Policy", "GDPR Compliance"]
            }
        ]
    }
}

REMEDIATION_POLICIES = {
    "SOC2": {
        "CC6.1": {
            "title": "Logical Access Control Policy",
            "policy_text": """LOGICAL ACCESS CONTROL POLICY

1. USER IDENTIFICATION AND AUTHENTICATION
   1.1 All system users shall be assigned unique user IDs that identify the individual accessing the system.
   1.2 Passwords shall meet the following complexity requirements:
       - Minimum 12 characters in length
       - At least one uppercase letter
       - At least one lowercase letter
       - At least one numeric character
       - At least one special character
   1.3 Multi-factor authentication (MFA) shall be required for:
       - All administrative accounts
       - Remote access via VPN
       - Access to production systems
       - Financial system access

2. ROLE-BASED ACCESS CONTROL (RBAC)
   2.1 Access permissions shall be assigned based on job function (role-based access).
   2.2 Access rights shall be granted through a formal request process with management approval.
   2.3 All access rights shall be reviewed quarterly by data owners.

3. ACCESS REVOCATION
   3.1 All access shall be terminated within 24 hours of employee termination.
   3.2 Temporary access shall automatically expire after 90 days unless renewed.
   3.3 Access revocation shall be documented and verified.

4. MONITORING AND AUDIT
   4.1 All authentication attempts (successful and failed) shall be logged.
   4.2 Logs shall be retained for a minimum of 12 months.
   4.3 Anomalous access patterns shall trigger security alerts.

Effective Date: [DATE]
Review Date: [DATE + 1 YEAR]
Approved By: [CISO/CTO]"""
        },
        "CC6.6": {
            "title": "Password and Authentication Policy",
            "policy_text": """PASSWORD AND AUTHENTICATION SECURITY POLICY

1. PASSWORD REQUIREMENTS
   1.1 All passwords shall:
       - Be a minimum of 12 characters
       - Not contain the user's username or email
       - Not be one of the previous 12 passwords used
       - Be changed every 90 days for privileged accounts
       - Be changed every 180 days for standard accounts

2. PASSWORD STORAGE AND TRANSMISSION
   2.1 Passwords shall never be stored in plain text.
   2.2 All passwords shall be stored using bcrypt or Argon2 hashing with salt.
   2.3 Passwords shall only be transmitted over encrypted channels (TLS 1.2+).
   2.4 Passwords shall never be logged or displayed in plain text.

3. MULTI-FACTOR AUTHENTICATION (MFA)
   3.1 MFA shall be enforced for:
       - All VPN connections
       - Cloud service access
       - Administrative consoles
       - Financial systems
       - Any system processing sensitive data
   3.2 Approved MFA methods:
       - Hardware tokens (YubiKey, RSA SecurID)
       - Authenticator apps (Microsoft, Google, Okta)
       - Push notifications to registered devices
   3.3 SMS-based MFA is prohibited for high-privilege accounts.

4. ACCOUNT LOCKOUT
   4.1 Accounts shall be locked after 5 failed login attempts.
   4.2 Lockout duration shall be minimum 30 minutes or until admin unlock.
   4.3 Failed login attempts shall be logged and monitored.

5. SERVICE ACCOUNTS
   5.1 Service account passwords shall be rotated every 90 days.
   5.2 Service accounts shall have minimum necessary privileges.
   5.3 Service account credentials shall be stored in secure vaults (HashiCorp Vault, CyberArk).

Effective Date: [DATE]
Review Date: [DATE + 1 YEAR]
Approved By: [CISO]"""
        },
        "CC7.2": {
            "title": "Vulnerability Management Policy",
            "policy_text": """VULNERABILITY MANAGEMENT POLICY

1. VULNERABILITY SCANNING
   1.1 Internal vulnerability scans shall be performed monthly.
   1.2 External vulnerability scans shall be performed quarterly.
   1.3 Scan results shall be reviewed within 48 hours of completion.
   1.4 All critical and high vulnerabilities shall be documented in the risk register.

2. PATCH MANAGEMENT
   2.1 Critical security patches shall be applied within 72 hours of release.
   2.2 High-risk patches shall be applied within 14 days.
   2.3 Medium-risk patches shall be applied within 30 days.
   2.4 Patch deployment shall be tested in non-production environments first.

3. PENETRATION TESTING
   3.1 External penetration tests shall be performed annually by qualified third party.
   3.2 Internal penetration tests shall be performed bi-annually.
   3.3 Critical findings shall be remediated within 30 days.
   3.4 Penetration test reports shall be retained for 3 years.

4. RISK SCORING AND PRIORITIZATION
   4.1 Vulnerabilities shall be scored using CVSS v3.1.
   4.2 Critical: CVSS 9.0-10.0 (24-hour remediation)
   4.3 High: CVSS 7.0-8.9 (72-hour remediation)
   4.4 Medium: CVSS 4.0-6.9 (30-day remediation)
   4.5 Low: CVSS 0.1-3.9 (90-day remediation)

5. EXCEPTION PROCESS
   5.1 Exceptions require documented justification and risk acceptance.
   5.2 Exceptions require CISO approval.
   5.3 Exceptions shall be reviewed quarterly.

Effective Date: [DATE]
Review Date: [DATE + 1 YEAR]
Approved By: [CISO]"""
        },
        "CC8.1": {
            "title": "Change Management Policy",
            "policy_text": """CHANGE MANAGEMENT POLICY

1. CHANGE REQUEST PROCESS
   1.1 All changes to production systems require a formal Change Request (CR).
   1.2 Change Requests shall include:
       - Detailed description of change
       - Business justification
       - Implementation plan
       - Rollback plan
       - Testing plan
       - Risk assessment
   1.3 All CRs shall be submitted at least 72 hours before planned implementation.

2. CHANGE APPROVAL
   2.1 Standard Changes: Team Lead approval
   2.2 Significant Changes: Director approval + CAB review
   2.3 Emergency Changes: CISO/CTO approval + post-implementation review
   2.4 CAB (Change Advisory Board) meets weekly to review significant changes.

3. TESTING REQUIREMENTS
   3.1 All changes shall be tested in non-production environment first.
   3.2 Unit testing, integration testing, and user acceptance testing required.
   3.3 Test results shall be documented and retained.
   3.4 Performance testing required for infrastructure changes.

4. DEPLOYMENT AND ROLLBACK
   4.1 Changes shall be deployed during approved maintenance windows.
   4.2 Deployment shall follow runbook procedures.
   4.3 Rollback procedures shall be tested prior to deployment.
   4.4 Post-implementation verification required within 24 hours.

5. DOCUMENTATION AND AUDIT
   5.1 All changes shall be documented in the change management system.
   5.2 Change logs shall be retained for 3 years.
   5.3 Monthly change reports shall be presented to leadership.
   5.4 Quarterly audits of change management compliance.

Effective Date: [DATE]
Review Date: [DATE + 1 YEAR]
Approved By: [CTO]"""
        },
        "CC9.1": {
            "title": "Incident Response Plan",
            "policy_text": """INCIDENT RESPONSE PLAN

1. INCIDENT CLASSIFICATION
   1.1 Level 1 - Critical: Data breach, ransomware, system compromise
   1.2 Level 2 - High: Malware infection, unauthorized access attempt, DoS attack
   1.3 Level 3 - Medium: Policy violation, suspicious activity, phishing attempt
   1.4 Level 4 - Low: Failed login attempts, minor policy deviation

2. RESPONSE TEAM
   2.1 Incident Response Team (IRT) composition:
       - Incident Commander (CISO or delegate)
       - Technical Lead
       - Communications Lead
       - Legal/Compliance Representative
       - Executive Sponsor (for Level 1 incidents)
   2.2 Contact information shall be maintained and updated quarterly.

3. RESPONSE PROCEDURES
   3.1 IDENTIFICATION: Monitor alerts, user reports, threat intelligence
   3.2 CONTAINMENT: Isolate affected systems, preserve evidence
   3.3 ERADICATION: Remove threat, patch vulnerabilities, reset credentials
   3.4 RECOVERY: Restore systems, verify integrity, monitor for recurrence
   3.5 LESSONS LEARNED: Document incident, update procedures

4. TIMELINE REQUIREMENTS
   4.1 Initial response: Within 15 minutes (Critical), 1 hour (High)
   4.2 Containment: Within 4 hours (Critical), 24 hours (High)
   4.3 Eradication: Within 24 hours (Critical), 72 hours (High)
   4.4 Recovery: Within 72 hours (Critical), 7 days (High)

5. NOTIFICATION REQUIREMENTS
   5.1 Executive notification: Within 1 hour (Level 1), 24 hours (Level 2)
   5.2 Regulatory notification: Within 72 hours (if required by law)
   5.3 Customer notification: As per legal and contractual requirements
   5.4 Law enforcement: At discretion of Legal/Executive

6. POST-INCIDENT REVIEW
   6.1 Post-incident review within 14 days of incident closure.
   6.2 Root cause analysis required for all Level 1 and Level 2 incidents.
   6.3 Action items tracked to completion.
   6.4 Updated procedures documented and communicated.

Effective Date: [DATE]
Review Date: [DATE + 1 YEAR]
Approved By: [CISO]"""
        }
    },
    "HIPAA": {
        "164.312(a)(1)": {
            "title": "Technical Safeguards - Access Control Policy",
            "policy_text": """TECHNICAL SAFEGUARDS - ACCESS CONTROL POLICY (HIPAA)

1. UNIQUE USER IDENTIFICATION
   1.1 Each user shall have a unique user ID for system access.
   1.2 Shared accounts are prohibited for individual users.
   1.3 User IDs shall be immediately deactivated upon termination.

2. EMERGENCY ACCESS PROCEDURE
   2.1 Emergency access accounts shall be documented and secured.
   2.2 Emergency account usage shall be logged and reviewed monthly.
   2.3 Emergency credentials shall be stored in physically secure location with dual custody.
   2.4 Emergency access procedure documentation shall be available to authorized personnel.

3. AUTOMATIC LOGOFF
   3.1 Sessions shall automatically terminate after 15 minutes of inactivity.
   3.2 Re-authentication required to resume session.
   3.3 Automatic logoff applies to all systems accessing ePHI.

4. ENCRYPTION AND DECRYPTION
   4.1 ePHI at rest shall be encrypted using AES-256.
   4.2 ePHI in transit shall be encrypted using TLS 1.2+.
   4.3 Encryption keys shall be managed per Key Management Policy.
   4.4 Mobile devices accessing ePHI require full disk encryption.

5. ACCESS CONTROL MECHANISMS
   5.1 Role-based access control (RBAC) shall be implemented.
   5.2 Minimum necessary access principle shall be enforced.
   5.3 Access requests require supervisor and data owner approval.

Effective Date: [DATE]
Approved By: [HIPAA Security Officer]"""
        },
        "164.308(a)(5)": {
            "title": "Security Awareness and Training Program",
            "policy_text": """SECURITY AWARENESS AND TRAINING PROGRAM (HIPAA)

1. INITIAL TRAINING
   1.1 All workforce members shall receive HIPAA training within 30 days of hire.
   1.2 Training shall cover:
       - Privacy Rule requirements
       - Security Rule requirements
       - Breach notification procedures
       - Sanction policies

2. ANNUAL RE-TRAINING
   2.1 Annual refresher training required for all workforce members.
   2.2 Training content updated annually to reflect current threats.
   2.3 Training completion documented and tracked.

3. ROLE-BASED TRAINING
   3.1 IT staff: Additional technical security training.
   3.2 Management: Security leadership and incident response training.
   3.3 Privacy Officers: Advanced privacy and compliance training.

4. SECURITY REMINDERS
   4.1 Monthly security awareness emails distributed.
   4.2 Quarterly security newsletter published.
   4.3 Annual simulated phishing exercises conducted.

5. PROTECTION FROM MALICIOUS SOFTWARE
   5.1 Anti-malware software required on all endpoints.
   5.2 Automatic updates enabled for anti-malware definitions.
   5.3 Scanning performed daily on all systems.

6. MONITORING AND DOCUMENTATION
   6.1 Training attendance tracked in Learning Management System.
   6.2 Training records retained for 6 years.
   6.3 Training effectiveness measured through assessments.

Effective Date: [DATE]
Approved By: [HIPAA Security Officer]"""
        },
        "164.312(e)(1)": {
            "title": "Transmission Security Policy",
            "policy_text": """TRANSMISSION SECURITY POLICY (HIPAA)

1. ENCRYPTED TRANSMISSIONS
   1.1 All transmissions of ePHI over networks shall use TLS 1.2 or higher.
   1.2 HTTPS required for all web applications handling ePHI.
   1.3 SFTP/SCP required for file transfers of ePHI.
   1.4 VPN required for remote access to systems containing ePHI.

2. INTEGRITY CONTROLS
   2.1 Message integrity verification using hash functions (SHA-256).
   2.2 Digital signatures for critical ePHI transmissions.
   2.3 Electronic signatures for authorized ePHI modifications.

3. NETWORK SECURITY
   3.1 Firewalls at all network boundaries.
   3.2 IDS/IPS monitoring for anomalous traffic.
   3.3 Network segmentation for systems containing ePHI.
   3.4 Wireless networks using WPA3 encryption.

4. THIRD-PARTY TRANSMISSIONS
   4.1 Business Associate Agreements required for third parties.
   4.2 Secure transmission methods required per BAA.
   4.3 Third-party connections monitored and logged.

5. MOBILE DEVICE TRANSMISSION
   5.1 Mobile device management (MDM) required for devices accessing ePHI.
   5.2 Remote wipe capability required.
   5.3 Data at rest encryption required.

Effective Date: [DATE]
Approved By: [HIPAA Security Officer]"""
        }
    },
    "ISO27001": {
        "A.5.5": {
            "title": "Access Control Policy",
            "policy_text": """ACCESS CONTROL POLICY (ISO 27001)

1. ACCESS CONTROL POLICY STATEMENT
   1.1 Access to information assets shall be controlled based on business need and least privilege.
   1.2 Access rights shall be granted, reviewed, and revoked according to defined procedures.
   1.3 All access shall be authenticated and authorized before use.

2. USER REGISTRATION AND DE-REGISTRATION
   2.1 Formal user registration and de-registration process required.
   2.2 Unique user IDs assigned to each individual.
   2.3 User access rights reviewed at least annually.
   2.4 Immediate revocation upon termination.

3. USER ACCESS RIGHTS
   3.1 Role-based access assigned based on job function.
   3.2 Privilege access granted only when necessary.
   3.3 segregation of duties enforced for critical functions.

4. PRIVILEGE MANAGEMENT
   4.1 Allocation and use of privileged rights restricted and controlled.
   4.2 Privileged rights granted through formal approval process.
   4.3 Privileged rights reviewed every 90 days.

5. INFORMATION ACCESS RESTRICTION
   5.1 Access rights to information defined per data classification.
   5.2 Confidential and restricted information requires additional authentication.
   5.3 Access logging for sensitive systems.

6. REMOTE ACCESS
   6.1 Remote access requires MFA.
   6.2 Remote access limited to authorized personnel.
   6.3 Remote access sessions monitored and logged.

Effective Date: [DATE]
Approved By: [CISO]"""
        },
        "A.5.12": {
            "title": "Incident Management Procedure",
            "policy_text": """INCIDENT MANAGEMENT PROCEDURE (ISO 27001)

1. INCIDENT MANAGEMENT OBJECTIVE
   1.1 Ensure consistent approach to information security incidents.
   1.2 Ensure timely and effective response to incidents.
   1.3 Enable learning from incidents to prevent recurrence.

2. INCIDENT REPORTING
   2.1 All suspected incidents reported within 4 hours.
   2.2 Incident reporting channels:
       - Security team email: security@company.com
       - Hotline: [PHONE NUMBER]
       - Online portal: https://security.company.com/report
   2.3 Anonymous reporting available.

3. INCIDENT RESPONSE
   3.1 Incidents categorized by severity:
       - Critical: Immediate response required (< 1 hour)
       - High: Urgent response required (< 4 hours)
       - Medium: Standard response required (< 24 hours)
       - Low: Normal response (< 5 business days)

4. INCIDENT INVESTIGATION
   4.1 Root cause analysis performed for all significant incidents.
   4.2 Evidence preserved for potential legal proceedings.
   4.3 Investigation documented in incident management system.

5. LESSONS LEARNED
   5.1 Post-incident review within 14 days.
   5.2 Improvement actions tracked to completion.
   5.3 Trends analyzed monthly for pattern identification.

6. METRICS AND REPORTING
   6.1 Key metrics tracked:
       - Mean time to detect (MTTD)
       - Mean time to respond (MTTR)
       - Mean time to resolve (MTTR)
       - Incident volume by category and severity

Effective Date: [DATE]
Approved By: [CISO]"""
        }
    }
}

GAP_CATEGORIES = {
    "CRITICAL": "Control completely missing or severely deficient",
    "HIGH": "Control exists but has significant gaps",
    "MEDIUM": "Control partially implemented with minor gaps",
    "LOW": "Control exists with minor documentation gaps"
}

EVIDENCE_FILE_TYPES = [
    "pdf", "docx", "doc", "txt", "xlsx", "xls", "pptx", "ppt", "md", "rtf"
]