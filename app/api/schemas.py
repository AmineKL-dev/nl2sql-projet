from pydantic import BaseModel
from typing import Optional, List, Any

class QueryRequest(BaseModel):
    user_query: str

class QueryResponse(BaseModel):
    status: str                         # "success" ou "error"
    user_query: str
    generated_sql: Optional[str] = None
    query_results: Optional[List[dict]] = None
    final_analysis: Optional[str] = None
    retry_count: int = 0
    error_message: Optional[str] = None