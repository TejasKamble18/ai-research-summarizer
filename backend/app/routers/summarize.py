from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List

from ..services.arxiv import search_arxiv
from ..utils.summarize import summarize_papers

router = APIRouter(tags=["summarize"])

class SummarizeIn(BaseModel):
    query: str = Field(..., min_length=3, description="Research topic to search")
    max_results: int = Field(5, ge=1, le=15)

class Paper(BaseModel):
    title: str
    authors: List[str]
    link: str
    abstract: str

class SummarizeOut(BaseModel):
    query: str
    summary: str
    papers: List[Paper]

@router.post("/summarize", response_model=SummarizeOut)
def summarize_endpoint(payload: SummarizeIn):
    try:
        papers = search_arxiv(payload.query, max_results=payload.max_results)
        if not papers:
            raise HTTPException(status_code=404, detail="No papers found")
        summary_text = summarize_papers(payload.query, papers)
        return {
            "query": payload.query,
            "summary": summary_text,
            "papers": papers,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
