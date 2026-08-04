from typing import TypedDict, List, Optional, Any
import pandas as pd

class AgentState(TypedDict):
    # Entrée de l'utilisateur
    user_query: str
    
    # Sorties de l'Agent 1 (NL2SQL)
    generated_sql: Optional[str]
    
    # Sorties de l'Agent 2 (Executor & Self-Healing)
    query_results: Optional[List[dict]]  # Résultat BigQuery sous forme de dict/json
    error_logs: Optional[str]            # Dernier message d'erreur SQL s'il y en a un
    retry_count: int                     # Compteur de tentatives de correction
    
    # Sortie de l'Agent 3 (Data Analyst)
    final_analysis: Optional[str]        # Synthèse métier pour l'utilisateur