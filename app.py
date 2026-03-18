import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Boost Alternance", page_icon="🎓")
st.title("🎓 Boost Alternance")

# On récupère la clé
api_key = st.sidebar.text_input("Clé API Gemini", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # --- PHASE DE DÉTECTION ---
        # On cherche tous les modèles qui supportent la génération de contenu
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        
        if not available_models:
            st.error("Aucun modèle trouvé pour cette clé API.")
        else:
            # On prend le premier modèle "flash" s'il existe, sinon le premier de la liste
            default_model = next((m for m in available_models if "flash" in m), available_models[0])
            
            # On affiche le modèle utilisé pour être sûr
            st.sidebar.write(f"Modèle actif : `{default_model}`")
            
            model = genai.GenerativeModel(default_model)
            
            profil = st.text_area("Colle ici l'offre ou le profil :", height=200)

            if st.button("Créer mon message d'approche"):
                if profil:
                    with st.spinner('L\'IA rédige...'):
                        prompt = f"Rédige un message d'approche LinkedIn court et percutant pour un étudiant en alternance basé sur ceci : {profil}"
                        response = model.generate_content(prompt)
                        st.success(response.text)
                else:
                    st.warning("Case vide !")

    except Exception as e:
        st.error(f"Erreur de configuration : {e}")
else:
    st.info("👋 Bienvenue ! Entre ta clé API Gemini dans la barre latérale pour commencer.")
