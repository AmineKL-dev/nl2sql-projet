from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from app.api.schemas import QueryRequest, QueryResponse
from app.agents.workflow import app_workflow

load_dotenv()

app = FastAPI(
    title="Plateforme d'Analytique Autonome (NL2SQL & Agentic AI)",
    description="API permettant d'interroger un Cloud Data Warehouse BigQuery en langage naturel.",
    version="1.0.0"
)

# Activation du CORS pour permettre la communication avec le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "online", "message": "L'API NL2SQL est opérationnelle."}

@app.post("/api/v1/query", response_model=QueryResponse)
async def process_user_query(request: QueryRequest):
    try:
        # Lancement du Workflow LangGraph Multi-Agents
        final_state = app_workflow.invoke({
            "user_query": request.user_query,
            "retry_count": 0
        })
        
        # Vérification si une erreur subsiste après les retries
        error_logs = final_state.get("error_logs")
        if error_logs and final_state.get("retry_count", 0) >= 3:
            return QueryResponse(
                status="error",
                user_query=request.user_query,
                generated_sql=final_state.get("generated_sql"),
                retry_count=final_state.get("retry_count", 0),
                error_message=f"Échec de l'exécution SQL après plusieurs essais : {error_logs}"
            )
            
        return QueryResponse(
            status="success",
            user_query=request.user_query,
            generated_sql=final_state.get("generated_sql"),
            query_results=final_state.get("query_results"),
            final_analysis=final_state.get("final_analysis"),
            retry_count=final_state.get("retry_count", 0)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))