import streamlit as st

from rag import load_models, ask
from config import DATA_DIR, TOP_K

# =====================================
# Page Configuration
# =====================================

st.set_page_config(
    page_title="OncoSearchRx",
    page_icon="🔬",
    layout="wide"
)

# =====================================
# Load Models (only once)
# =====================================

@st.cache_resource
def initialize():

    load_models(DATA_DIR)

initialize()

# =====================================
# Header
# =====================================

st.title("OncoSearchRx")

st.caption("AI-powered Semantic Oncology Therapeutics Explorer")

st.divider()

# =====================================
# Sidebar
# =====================================

st.sidebar.title("OncoSearchRx")

st.sidebar.markdown("---")

st.sidebar.subheader("Knowledge Base")

st.sidebar.write("Drug Documents")

st.sidebar.markdown("---")

top_k = st.sidebar.slider(

    "Top-K Retrieval",

    min_value=1,

    max_value=10,

    value=TOP_K

)

st.sidebar.markdown("---")

st.sidebar.subheader("Example Questions")

st.sidebar.markdown("""
- Which drugs target TP53?

- Explain Bendamustine.

- Compare Cisplatin and Carboplatin.

- Which drugs are relevant for melanoma?

- EGFR inhibitors
""")

# =====================================
# Query Box
# =====================================

query = st.text_input(

    "Ask a question",

    placeholder="Example: Which drugs target TP53?"

)

# =====================================
# Search
# =====================================

if query:

    with st.spinner("Searching knowledge base..."):

        result = ask(query, top_k)

    st.divider()

    st.subheader("Generated Response")

    st.write(result["answer"])

    st.divider()

    st.subheader("Retrieved Evidence")

    for i, doc in enumerate(result["retrieved_documents"], start=1):

        with st.expander(
            f"{i}. {doc['metadata']['drug_name']} "
            f"(Similarity: {doc['score']:.3f})"
        ):

            st.markdown("### Document")

            st.write(doc["document"])

            if doc["raw_data"]:

                st.markdown("### Metadata")

                st.json(doc["raw_data"])