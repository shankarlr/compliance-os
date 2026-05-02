# API Backend for AUDIT-READY SENTINEL
from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os
import json
from datetime import datetime

from core.gap_analyzer import ComplianceGapAnalyzer, GapAnalysisReport

app = FastAPI(title="AUDIT-READY SENTINEL API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalysisRequest(BaseModel):
    company_name: str
    standard: str
    documents: List[dict]


class AnalysisResponse(BaseModel):
    status: str
    results: Optional[dict] = None
    error: Optional[str] = None


@app.get("/")
def root():
    return {"message": "AUDIT-READY SENTINEL API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.post("/api/v1/analyze")
async def analyze_compliance(request: AnalysisRequest, groq_api_key: Optional[str] = None):
    """Analyze compliance documents against standards"""
    try:
        analyzer = ComplianceGapAnalyzer(groq_api_key=groq_api_key)
        
        results = analyzer.analyze_documents(
            documents=request.documents,
            company_name=request.company_name,
            standard=request.standard
        )
        
        return AnalysisResponse(
            status="success",
            results=json.loads(analyzer.generate_json_report(results))
        )
    except Exception as e:
        return AnalysisResponse(
            status="error",
            error=str(e)
        )


@app.post("/api/v1/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload and process a document"""
    content = await file.read()
    
    return {
        "filename": file.filename,
        "size": len(content),
        "type": file.content_type,
        "status": "uploaded"
    }


@app.get("/api/v1/standards")
def get_standards():
    """Get available compliance standards"""
    return {
        "standards": ["SOC2", "HIPAA", "ISO27001"],
        "controls": {
            "SOC2": 11,
            "HIPAA": 13,
            "ISO27001": 14
        }
    }


@app.get("/api/v1/remediation/{standard}/{control_id}")
def get_remediation(standard: str, control_id: str):
    """Get remediation policy for a control"""
    from data.standards.compliance_standards import REMEDIATION_POLICIES
    
    if standard in REMEDIATION_POLICIES:
        if control_id in REMEDIATION_POLICIES[standard]:
            return REMEDIATION_POLICIES[standard][control_id]
    
    return {"error": "Remediation policy not found"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)