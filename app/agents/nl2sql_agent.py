import os
import re
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from app.core.schema_context import BIGQUERY_SCHEMA_PROMPT
from app.agents.state import AgentState

SYSTEM_PROMPT = """Tu es un expert Data Analyst spécialisé en SQL Google BigQuery.
Convertis la question métier de l'utilisateur en une requête SQL BigQuery valide.

Voici le schéma strict de la base de données :
{schema}

Consignes strictes :
1. Génère UNIQUEMENT des requêtes de LECTURE (SELECT). Aucune modification de données (Pas de DROP, DELETE, UPDATE, INSERT).
2. Utilise la syntaxe exacte de Google BigQuery (ex: `project_id.dataset.table`).
3. Si la question contient une erreur SQL précédente ({error_logs}), corrige la requête SQL en tenant compte de l'erreur.
4. Réponds UNIQUEMENT avec le code SQL. Ne mets AUCUN texte avant ou après, et n'utilise pas de balises Markdown comme ```sql.
"""

def clean_sql_output(raw_sql: str) -> str:
    """Nettoie la réponse LLM pour supprimer les balises Markdown éventuelles."""
    cleaned = re.sub(r'```sql\s*', '', raw_sql, flags=re.IGNORECASE)
    cleaned = re.sub(r'```\s*', '', cleaned)
    return cleaned.strip()

def nl2sql_node(state: AgentState) -> dict:
    """Nœud LangGraph : Génère ou corrige la requête SQL à partir de la question utilisateur."""
    user_query = state["user_query"]
    error_logs = state.get("error_logs", "Aucune erreur")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "Question : {question}\nErreurs précédentes à corriger : {error_logs}")
    ])
    
    # Modèle Groq gratuit et ultra-rapide
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        temperature=0.0
    )
    
    chain = prompt | llm
    
    response = chain.invoke({
        "schema": BIGQUERY_SCHEMA_PROMPT,
        "question": user_query,
        "error_logs": error_logs
    })
    
    cleaned_sql = clean_sql_output(response.content)
    
    return {"generated_sql": cleaned_sql}