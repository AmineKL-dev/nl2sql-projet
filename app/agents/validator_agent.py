from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from app.agents.state import AgentState

VALIDATOR_PROMPT = """Tu es un auditeur et contrôleur de qualité SQL pour BigQuery.
Ta seule tâche est de vérifier si la requête SQL générée répond FIDELEMENT et CORRECTEMENT à la question métier de l'utilisateur.

Règles de contrôle strictes :
1. PAYS vs AGREGATS : Si la question demande des "pays", la requête exclut-elle les agrégats continentaux/mondiaux (ex: 'World', 'Asia', 'Americas') ?
2. METRIQUE EXACTE : Si la question parle de "rendement" (yield), de "population" ou de "production", la requête utilise-t-elle la bonne colonne/table ?
3. SECURITE : La requête est-elle strictement un SELECT (aucune modification) ?

Si la requête est VALIDE, réponds uniquement : OK
Si la requête est INVALIDES, réponds avec un message d'explication court expliquant le problème à corriger.
"""

def validator_node(state: AgentState) -> dict:
    """Nœud LangGraph : Valide la cohérence sémantique de la requête SQL."""
    user_query = state["user_query"]
    generated_sql = state.get("generated_sql", "")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", VALIDATOR_PROMPT),
        ("user", "Question utilisateur : {question}\nRequête SQL à vérifier :\n{sql}")
    ])
    
    # Utilisation du modèle rapide pour une validation en quelques millisecondes
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        temperature=0.0
    )
    
    chain = prompt | llm
    response = chain.invoke({"question": user_query, "sql": generated_sql}).content.strip()
    
    if response == "OK":
        return {"error_logs": None}
    else:
        print(f" [Refus du Validateur Sémantique] : {response}")
        return {
            "error_logs": f"Erreur sémantique détectée par le validateur : {response}",
            "retry_count": state.get("retry_count", 0) + 1
        }