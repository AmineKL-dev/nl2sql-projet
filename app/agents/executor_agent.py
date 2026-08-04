from app.agents.state import AgentState
from app.core.bigquery_client import execute_bigquery_sql

def executor_node(state: AgentState) -> dict:
    """Nœud LangGraph : Tente d'exécuter le SQL généré sur BigQuery."""
    sql = state.get("generated_sql")
    retry_count = state.get("retry_count", 0)

    if not sql:
        return {
            "error_logs": "Aucune requête SQL n'a été fournie.",
            "retry_count": retry_count + 1
        }

    # Exécution sur BigQuery
    success, result_or_error = execute_bigquery_sql(sql)

    if success:
        return {
            "query_results": result_or_error,
            "error_logs": None
        }
    else:
        print(f"[Erreur BigQuery - Tentative {retry_count + 1}] : {result_or_error}")
        return {
            "error_logs": result_or_error,
            "retry_count": retry_count + 1
        }