import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from dotenv import load_dotenv
from app.agents.nl2sql_agent import nl2sql_node
from app.agents.executor_agent import executor_node

load_dotenv()

if __name__ == "__main__":
    initial_state = {
        "user_query": "Affiche les 5 pays ayant la plus grande production agricole en 2022.",
        "retry_count": 0
    }
    
    print("--- 1. Génération du SQL avec Groq ---")
    gen_result = nl2sql_node(initial_state)
    print(f"SQL : {gen_result['generated_sql']}\n")
    
    # Mettre à jour l'état avec le SQL généré
    initial_state.update(gen_result)
    
    print("--- 2. Exécution sur BigQuery ---")
    exec_result = executor_node(initial_state)
    
    if exec_result.get("error_logs"):
        print(f" Échec : {exec_result['error_logs']}")
    else:
        print(" Succès ! Résultats récupérés depuis BigQuery :")
        print(exec_result["query_results"])