from langgraph.graph import StateGraph, END
from app.agents.state import AgentState
from app.agents.nl2sql_agent import nl2sql_node
from app.agents.validator_agent import validator_node
from app.agents.executor_agent import executor_node
from app.agents.analyst_agent import analyst_node

# 1. Condition d'aiguillage post-VALIDATION sémantique
def check_validation(state: AgentState) -> str:
    """Vérifie si le validateur sémantique a détecté un problème."""
    error = state.get("error_logs")
    retry_count = state.get("retry_count", 0)
    
    if error and retry_count < 3:
        return "generate_sql" # Si invalide -> On fait corriger le SQL par l'Agent 1
    return "execute_sql"     # Si valide -> On passe à l'exécution sur BigQuery

# 2. Condition d'aiguillage post-EXÉCUTION BigQuery
def check_execution(state: AgentState) -> str:
    """Vérifie si la requête a réussi sur BigQuery ou a levé une erreur technique."""
    error = state.get("error_logs")
    retry_count = state.get("retry_count", 0)
    
    if error and retry_count < 3:
        return "generate_sql"      # Si erreur SQL BigQuery -> Auto-correction (Self-Healing)
    return "synthesize_analysis"  # Si succès (ou max retries) -> Synthèse métier

# 3. Construction du Graphe d'État
builder = StateGraph(AgentState)

# Ajout des 4 Nœuds
builder.add_node("generate_sql", nl2sql_node)
builder.add_node("validate_sql", validator_node)
builder.add_node("execute_sql", executor_node)
builder.add_node("synthesize_analysis", analyst_node)

# Point d'Entrée
builder.set_entry_point("generate_sql")

# Étape 1 : Génération -> Validation
builder.add_edge("generate_sql", "validate_sql")

# Étape 2 (Conditionnelle) : Validation -> (Génération si Erreur) OU (Exécution si OK)
builder.add_conditional_edges(
    "validate_sql",
    check_validation,
    {
        "generate_sql": "generate_sql",
        "execute_sql": "execute_sql"
    }
)

# Étape 3 (Conditionnelle) : Exécution -> (Génération si Erreur SQL) OU (Synthèse si Succès)
builder.add_conditional_edges(
    "execute_sql",
    check_execution,
    {
        "generate_sql": "generate_sql",
        "synthesize_analysis": "synthesize_analysis"
    }
)

# Étape 4 : Synthèse -> Fin du Graphe
builder.add_edge("synthesize_analysis", END)

# Compilation du Workflow
app_workflow = builder.compile()