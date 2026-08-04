from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from app.agents.state import AgentState

SYSTEM_PROMPT = """Tu es un expert Data Analyst spécialisé dans le secteur agricole et climatique.
Reçois les données brutes extraites de la base de données et rédige une synthèse claire, synthétique et pertinente en réponse à la question initiale de l'utilisateur.

Format souhaité :
- Une phrase de conclusion directe répondant à la question.
- Les chiffres ou faits clés mis en avant (sous forme de puces).
- Une courte remarque analytique ou nuance métier si pertinente (ex: distinction entre pays et aggregates régionaux/mondiaux).

Consignes :
- Rédige en français clair et professionnel.
- Ne mentionne pas de terme technique SQL ou BigQuery à l'utilisateur final.
"""

def analyst_node(state: AgentState) -> dict:
    """Nœud LangGraph : Synthétise les résultats BigQuery en réponse métier."""
    user_query = state["user_query"]
    results = state.get("query_results", [])
    
    if not results:
        return {"final_analysis": "Aucune donnée n'a été trouvée pour répondre à cette requête."}
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "Question utilisateur : {question}\nDonnées brutes BigQuery : {data}")
    ])
    
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        temperature=0.3  # Légère créativité pour la rédaction textuelle
    )
    
    chain = prompt | llm
    
    response = chain.invoke({
        "question": user_query,
        "data": str(results)
    })
    
    return {"final_analysis": response.content}