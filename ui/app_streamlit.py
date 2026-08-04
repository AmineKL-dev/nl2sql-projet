import streamlit as st
import requests
import pandas as pd
import os

DEFAULT_API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1/query")

# Configuration de la page Streamlit
st.set_page_config(
    page_title="Data Analyst Virtuel - Agrotech & Climat",
    page_icon="🌾",
    layout="wide"
)

# En-tête de l'application
st.title("🌾 Assistant Analytique Autonome (NL2SQL)")
st.markdown("""
Posez vos questions métiers en langage naturel sur la production agricole, le climat et les données macroéconomiques. 
Le système d'IA agentique traduit votre question en SQL, l'exécute sur **Google BigQuery** et vous fournit une synthèse.
""")

st.divider()

# Barre latérale (Sidebar) pour la configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_url = st.text_input("URL de l'API Backend", value=DEFAULT_API_URL)
    st.info("Ce système s'appuie sur LangGraph, Groq (Llama 3.3) et Google BigQuery.")

# Zone de saisie utilisateur
query_input = st.text_area(
    "Quelle est votre question métier ?", 
    placeholder="Exemple : Compare la production agricole globale de 2022 à celle de 2021.",
    height=100
)

col1, col2 = st.columns([1, 5])
with col1:
    submit_button = st.button("🚀 Analyser", use_container_width=True)

if submit_button:
    if not query_input.strip():
        st.warning("Veuillez saisir une question avant de lancer l'analyse.")
    else:
        with st.spinner("Les agents IA analysent le schéma, génèrent la requête SQL et exécutent l'analyse..."):
            try:
                # Appel à l'API FastAPI
                response = requests.post(
                    api_url, 
                    json={"user_query": query_input.strip()},
                    timeout=60
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if data.get("status") == "success":
                        st.success("Analyse terminée avec succès !")
                        
                        # 1. Résultat Métier (Synthèse par l'Agent Data Analyst)
                        st.subheader("📊 Synthèse Métier")
                        st.markdown(data.get("final_analysis", "Aucune synthèse disponible."))
                        
                        st.divider()
                        
                        # 2. Détails Techniques (SQL & Tableau de données)
                        col_left, col_right = st.columns(2)
                        
                        with col_left:
                            with st.expander("🛠️ Requête SQL Générée (Dialecte BigQuery)"):
                                st.code(data.get("generated_sql"), language="sql")
                                st.caption(f"Nombre de retries d'auto-correction : {data.get('retry_count', 0)}")
                                
                        with col_right:
                            with st.expander("🔢 Données Brutes Reçues (BigQuery)"):
                                results = data.get("query_results")
                                if results:
                                    df = pd.DataFrame(results)
                                    st.dataframe(df, use_container_width=True)
                                else:
                                    st.write("Aucune ligne retournée.")
                    else:
                        st.error(f" Erreur lors du traitement : {data.get('error_message')}")
                        if data.get("generated_sql"):
                            with st.expander("Voir le SQL en erreur"):
                                st.code(data.get("generated_sql"), language="sql")
                else:
                    st.error(f"Erreur du serveur (Code {response.status_code}) : {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Impossible de se connecter à l'API FastAPI. Assurez-vous que le serveur FastAPI est bien démarré sur http://localhost:8000.")
            except Exception as e:
                st.error(f"Une erreur est survenue : {str(e)}")