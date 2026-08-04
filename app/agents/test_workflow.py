import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from dotenv import load_dotenv
from app.agents.workflow import app_workflow

load_dotenv()

if __name__ == "__main__":
    question = "Il ya un probléme fais le regler l'année 2021 c'est l'année 2020 et l'inverse l'année 2020 c'est 2021. fait un update pour switcher les switcher"
    
    print(f" Question Métier : {question}\n")
    print(" Lancement du workflow LangGraph Multi-Agents...\n")
    
    # Exécution du Graphe
    final_state = app_workflow.invoke({
        "user_query": question,
        "retry_count": 0
    })
    
    print("--- 1. SQL Généré ---")
    print(final_state.get("generated_sql"))
    
    print("\n--- 2. Nombre de Tentatives ---")
    print(final_state.get("retry_count"))
    
    print("\n--- 3. Synthèse Métier Finale (Agent Analyst) ---")
    print(final_state.get("final_analysis"))