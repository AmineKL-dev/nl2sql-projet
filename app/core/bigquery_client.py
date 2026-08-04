import os
from google.cloud import bigquery
from typing import Tuple, List, Dict, Any

def execute_bigquery_sql(sql_query: str) -> Tuple[bool, Any]:
    """Exécute une requête SQL sur BigQuery."""
    try:
        # Récupère le project ID depuis les variables d'environnement
        project_id = os.getenv("GCP_PROJECT_ID")
        
        # Initialise le client avec le projet explicite
        if project_id:
            client = bigquery.Client(project=project_id)
        else:
            client = bigquery.Client()
            
        forbidden_keywords = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
        if any(keyword in sql_query.upper() for keyword in forbidden_keywords):
            return False, "Sécurité : Seules les requêtes SELECT sont autorisées."

        query_job = client.query(sql_query)
        results = query_job.result()
        
        rows = [dict(row) for row in results]
        return True, rows

    except Exception as e:
        return False, str(e)