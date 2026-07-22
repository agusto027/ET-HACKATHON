import streamlit as st
import os
from utils.document_processor import process_documents, get_vector_store
from utils.ai_engine import ask_question, check_compliance, extract_knowledge_graph
from utils.sample_loader import load_sample_docs

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="IndustrialMind AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }

    .stApp {
        background-color: #0D0F14;
        color: #E8EAF0;
    }

    [data-testid="stSidebar"] {
        background-color: #131720;
        border-right: 1px solid #1E2535;
    }

    .main-header {
        background: linear-gradient(135deg, #0D0F14 0%, #131720 100%);
        border-bottom: 1px solid #1E2535;
        padding: 1.5rem 0;
        margin-bottom: 2rem;
    }

    .logo-text {
        font-size: 1.8rem;
        font-weight: 700;
        color: #E8EAF0;
        letter-spacing: -0.03em;
    }

    .logo-accent {
        color: #4DFFA0;
    }

    .tagline {
        font-size: 0.85rem;
        color: #6B7A9B;
        font-family: 'JetBrains Mono', monospace;
        margin-top: 0.2rem;
    }

    .metric-card {
        background: #131720;
        border: 1px solid #1E2535;
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
    }

    .metric-number {
        font-size: 2rem;
        font-weight: 700;
        color: #4DFFA0;
        font-family: 'JetBrains Mono', monospace;
    }

    .metric-label {
        font-size: 0.8rem;
        color: #6B7A9B;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    .chat-user {
        background: #1A2038;
        border: 1px solid #2A3550;
        border-radius: 12px 12px 4px 12px;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
        margin-left: 15%;
        color: #E8EAF0;
    }

    .chat-ai {
        background: #0F1A10;
        border: 1px solid #1E3525;
        border-left: 3px solid #4DFFA0;
        border-radius: 4px 12px 12px 12px;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
        margin-right: 15%;
        color: #E8EAF0;
    }

    .source-tag {
        display: inline-block;
        background: #1E2535;
        border: 1px solid #2A3550;
        border-radius: 4px;
        padding: 0.2rem 0.6rem;
        font-size: 0.72rem;
        color: #4DFFA0;
        font-family: 'JetBrains Mono', monospace;
        margin: 0.2rem 0.2rem 0 0;
    }

    .compliance-pass {
        background: #0F1A10;
        border: 1px solid #1E3525;
        border-left: 4px solid #4DFFA0;
        border-radius: 6px;
        padding: 1rem;
        margin: 0.5rem 0;
    }

    .compliance-fail {
        background: #1A0F0F;
        border: 1px solid #352020;
        border-left: 4px solid #FF4D4D;
        border-radius: 6px;
        padding: 1rem;
        margin: 0.5rem 0;
    }

    .compliance-warn {
        background: #1A1500;
        border: 1px solid #352D00;
        border-left: 4px solid #FFD700;
        border-radius: 6px;
        padding: 1rem;
        margin: 0.5rem 0;
    }

    .stButton > button {
        background: #4DFFA0;
        color: #0D0F14;
        border: none;
        border-radius: 6px;
        font-weight: 600;
        font-family: 'Space Grotesk', sans-serif;
        padding: 0.5rem 1.5rem;
        transition: all 0.2s;
    }

    .stButton > button:hover {
        background: #6DFFB0;
        color: #0D0F14;
    }

    .section-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #E8EAF0;
        margin-bottom: 0.5rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        background: #131720;
        border-bottom: 1px solid #1E2535;
        gap: 0;
    }

    .stTabs [data-baseweb="tab"] {
        color: #6B7A9B;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 500;
        padding: 0.8rem 1.5rem;
    }

    .stTabs [aria-selected="true"] {
        color: #4DFFA0 !important;
        border-bottom: 2px solid #4DFFA0 !important;
        background: transparent !important;
    }

    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: #131720 !important;
        border: 1px solid #2A3550 !important;
        color: #E8EAF0 !important;
        border-radius: 6px !important;
        font-family: 'Space Grotesk', sans-serif !important;
    }

    .badge-green { color: #4DFFA0; font-weight: 600; }
    .badge-red { color: #FF4D4D; font-weight: 600; }
    .badge-yellow { color: #FFD700; font-weight: 600; }

    hr { border-color: #1E2535; }

    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0D0F14; }
    ::-webkit-scrollbar-thumb { background: #2A3550; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ─── Session State ────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "doc_names" not in st.session_state:
    st.session_state.doc_names = []
if "api_key" not in st.session_state:
    st.session_state.api_key = ""


# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 1rem 0 1.5rem 0;">
        <div class="logo-text">Industrial<span class="logo-accent">Mind</span></div>
        <div class="tagline">// unified knowledge intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── API Key (OpenAI) ──────────────────────────────────────────────────────
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        value=st.session_state.api_key,
        help="Your key is never stored or sent anywhere except OpenAI"
    )
    if api_key:
        st.session_state.api_key = api_key

    st.markdown("---")

    # Document Upload
    st.markdown('<div class="section-title">📂 Document Library</div>', unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload industrial documents",
        type=["pdf", "txt", "docx"],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⚡ Load Samples", use_container_width=True):
            if not st.session_state.api_key:
                st.error("Add your OpenAI API key first")
            else:
                with st.spinner("Loading sample docs & creating embeddings..."):
                    sample_texts = load_sample_docs()
                    st.session_state.vector_store = get_vector_store(sample_texts, st.session_state.api_key)
                    st.session_state.doc_names = list(sample_texts.keys())
                    st.success(f"✓ {len(sample_texts)} docs loaded")

    with col2:
        if uploaded_files and st.button("📥 Process", use_container_width=True):
            if not st.session_state.api_key:
                st.error("Add your OpenAI API key first")
            else:
                with st.spinner("Processing & embedding..."):
                    doc_texts = process_documents(uploaded_files)
                    st.session_state.vector_store = get_vector_store(doc_texts, st.session_state.api_key)
                    st.session_state.doc_names = list(doc_texts.keys())
                    st.success(f"✓ {len(doc_texts)} docs indexed")

    if st.session_state.doc_names:
        st.markdown("**Indexed documents:**")
        for name in st.session_state.doc_names:
            st.markdown(f"<span class='source-tag'>📄 {name[:30]}</span>", unsafe_allow_html=True)

    st.markdown("---")

    if st.session_state.vector_store:
        st.markdown('<div class="section-title">📊 System Status</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{len(st.session_state.doc_names)}</div>
            <div class="metric-label">Documents Indexed</div>
        </div>
        <div class="metric-card">
            <div class="metric-number">{len(st.session_state.messages) // 2}</div>
            <div class="metric-label">Queries Answered</div>
        </div>
        """, unsafe_allow_html=True)


# ─── Main Area ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1 style="font-size:2rem; font-weight:700; margin:0; color:#E8EAF0;">
        ⚙️ Industrial<span style="color:#4DFFA0;">Mind</span> AI
    </h1>
    <p style="color:#6B7A9B; margin:0.3rem 0 0 0; font-size:0.9rem;">
        Unified Asset & Operations Knowledge Intelligence Platform
    </p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Knowledge Copilot",
    "✅ Compliance Checker",
    "🕸️ Knowledge Graph",
    "📖 How to Use"
])


# ──────────────────────────────────────────────────────────────────────────────
# TAB 1: Knowledge Copilot
# ──────────────────────────────────────────────────────────────────────────────
with tab1:
    if not st.session_state.vector_store:
        st.info("👈 Load sample documents or upload your own from the sidebar to get started.")
    else:
        st.markdown("**Quick questions to try:**")
        sample_qs = [
            "What is the maintenance schedule for the centrifugal pump?",
            "What PPE is required when working in the hydrogen sulfide zone?",
            "What are the lockout/tagout procedures for electrical equipment?",
            "What are the inspection intervals for pressure vessels?",
            "List all safety procedures related to confined space entry"
        ]
        cols = st.columns(3)
        for i, q in enumerate(sample_qs):
            with cols[i % 3]:
                if st.button(q[:45] + "...", key=f"sq_{i}", use_container_width=True):
                    st.session_state.messages.append({"role": "user", "content": q})
                    with st.spinner("Searching knowledge base..."):
                        answer = ask_question(q, st.session_state.vector_store, st.session_state.api_key)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    st.rerun()

        st.markdown("---")

        chat_container = st.container()
        with chat_container:
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    st.markdown(f'<div class="chat-user">🧑‍🔧 {msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    content = msg["content"]
                    if "**Sources:**" in content:
                        parts = content.split("**Sources:**")
                        main = parts[0]
                        sources = parts[1] if len(parts) > 1 else ""
                        st.markdown(f'<div class="chat-ai">🤖 {main}', unsafe_allow_html=True)
                        if sources.strip():
                            for src in sources.strip().split(","):
                                st.markdown(f'<span class="source-tag">📄 {src.strip()}</span>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="chat-ai">🤖 {content}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        with st.container():
            col_input, col_send = st.columns([5, 1])
            with col_input:
                user_input = st.text_input(
                    "Ask anything about your documents...",
                    placeholder="e.g. What is the procedure for emergency shutdown of Boiler B-201?",
                    label_visibility="collapsed",
                    key="chat_input"
                )
            with col_send:
                send = st.button("Ask →", use_container_width=True)

        if send and user_input:
            st.session_state.messages.append({"role": "user", "content": user_input})
            with st.spinner("Searching knowledge base..."):
                answer = ask_question(user_input, st.session_state.vector_store, st.session_state.api_key)
            st.session_state.messages.append({"role": "assistant", "content": answer})
            st.rerun()

        if st.session_state.messages:
            if st.button("🗑️ Clear Chat", key="clear"):
                st.session_state.messages = []
                st.rerun()


# ──────────────────────────────────────────────────────────────────────────────
# TAB 2: Compliance Checker
# ──────────────────────────────────────────────────────────────────────────────
with tab2:
    st.markdown("### Regulatory Compliance Checker")
    st.markdown(
        '<p style="color:#6B7A9B;">Check your uploaded documents against industrial regulations (Factory Act, OISD, PESO). '
        'The AI scans for gaps and generates a compliance report.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.vector_store:
        st.info("👈 Load documents first from the sidebar.")
    else:
        regulation = st.selectbox(
            "Select regulation to check against:",
            [
                "Factory Act 1948 — General Safety Requirements",
                "OISD-GDN-169 — Safety Management System",
                "OISD-STD-105 — Work Permit System",
                "PESO — Pressure Vessel Inspection Standards",
                "DGMS — Mining Safety Regulations",
                "Custom (describe below)"
            ]
        )

        custom_reg = ""
        if "Custom" in regulation:
            custom_reg = st.text_area(
                "Describe the requirements to check:",
                placeholder="e.g. All confined space entries must have a written permit, gas testing record, and rescue plan..."
            )

        if st.button("🔍 Run Compliance Check", use_container_width=False):
            reg_text = custom_reg if custom_reg else regulation
            with st.spinner("Analysing documents against regulation..."):
                results = check_compliance(reg_text, st.session_state.vector_store, st.session_state.api_key)

            st.markdown("---")
            st.markdown("### Compliance Report")

            score = results.get("score", 0)
            score_color = "#4DFFA0" if score >= 70 else "#FFD700" if score >= 40 else "#FF4D4D"
            st.markdown(f"""
            <div class="metric-card" style="text-align:center; margin-bottom:1.5rem;">
                <div style="font-size:3rem; font-weight:700; color:{score_color}; font-family:'JetBrains Mono';">
                    {score}%
                </div>
                <div class="metric-label">Overall Compliance Score</div>
            </div>
            """, unsafe_allow_html=True)

            items = results.get("items", [])
            passes = [i for i in items if i.get("status") == "pass"]
            fails = [i for i in items if i.get("status") == "fail"]
            warns = [i for i in items if i.get("status") == "warn"]

            col_p, col_f, col_w = st.columns(3)
            with col_p:
                st.markdown(f'<div class="metric-card"><div class="metric-number badge-green">{len(passes)}</div><div class="metric-label">Compliant</div></div>', unsafe_allow_html=True)
            with col_f:
                st.markdown(f'<div class="metric-card"><div class="metric-number badge-red">{len(fails)}</div><div class="metric-label">Gaps Found</div></div>', unsafe_allow_html=True)
            with col_w:
                st.markdown(f'<div class="metric-card"><div class="metric-number badge-yellow">{len(warns)}</div><div class="metric-label">Needs Review</div></div>', unsafe_allow_html=True)

            if fails:
                st.markdown("#### ❌ Critical Gaps")
                for item in fails:
                    st.markdown(f"""
                    <div class="compliance-fail">
                        <strong style="color:#FF4D4D;">{item.get('requirement', 'Unknown')}</strong><br>
                        <span style="color:#C8D0E8; font-size:0.88rem;">{item.get('finding', '')}</span>
                    </div>
                    """, unsafe_allow_html=True)

            if warns:
                st.markdown("#### ⚠️ Needs Attention")
                for item in warns:
                    st.markdown(f"""
                    <div class="compliance-warn">
                        <strong style="color:#FFD700;">{item.get('requirement', 'Unknown')}</strong><br>
                        <span style="color:#C8D0E8; font-size:0.88rem;">{item.get('finding', '')}</span>
                    </div>
                    """, unsafe_allow_html=True)

            if passes:
                st.markdown("#### ✅ Compliant Areas")
                for item in passes:
                    st.markdown(f"""
                    <div class="compliance-pass">
                        <strong style="color:#4DFFA0;">{item.get('requirement', 'Unknown')}</strong><br>
                        <span style="color:#C8D0E8; font-size:0.88rem;">{item.get('finding', '')}</span>
                    </div>
                    """, unsafe_allow_html=True)

            summary = results.get("summary", "")
            if summary:
                st.markdown("#### 📋 AI Summary & Recommendations")
                st.markdown(f'<div class="chat-ai" style="margin-top:1rem;">{summary}</div>', unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────────
# TAB 3: Knowledge Graph
# ──────────────────────────────────────────────────────────────────────────────
with tab3:
    st.markdown("### Knowledge Graph Explorer")
    st.markdown(
        '<p style="color:#6B7A9B;">Visualise relationships between equipment, procedures, personnel, and regulations extracted from your documents.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.vector_store:
        st.info("👈 Load documents first from the sidebar.")
    else:
        query_topic = st.text_input(
            "Enter a topic to map:",
            placeholder="e.g. centrifugal pump, confined space, boiler maintenance...",
            key="graph_input"
        )

        if st.button("🕸️ Generate Knowledge Map", key="gen_graph"):
            if query_topic:
                with st.spinner("Extracting entities and relationships..."):
                    graph_data = extract_knowledge_graph(query_topic, st.session_state.vector_store, st.session_state.api_key)

                st.markdown(f"#### Knowledge Map: `{query_topic}`")

                nodes = graph_data.get("nodes", [])
                edges = graph_data.get("edges", [])
                categories = graph_data.get("categories", {})

                category_colors = {
                    "Equipment": "#4DFFA0",
                    "Procedure": "#4D9FFF",
                    "Regulation": "#FFD700",
                    "Personnel": "#FF9F4D",
                    "Hazard": "#FF4D4D",
                    "Chemical": "#CF4DFF",
                    "Document": "#4DFFFF"
                }

                st.markdown("**Entity Types:**")
                legend_html = ""
                for cat, color in category_colors.items():
                    legend_html += f'<span style="background:{color}22; border:1px solid {color}; color:{color}; border-radius:4px; padding:0.2rem 0.7rem; font-size:0.78rem; margin:0.2rem; display:inline-block; font-family:JetBrains Mono,monospace;">{cat}</span>'
                st.markdown(legend_html, unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                if edges:
                    st.markdown("**Relationships discovered:**")
                    for edge in edges:
                        src_color = category_colors.get(categories.get(edge.get('source', ''), ''), '#6B7A9B')
                        tgt_color = category_colors.get(categories.get(edge.get('target', ''), ''), '#6B7A9B')
                        st.markdown(
                            f'<div style="background:#131720; border:1px solid #1E2535; border-radius:6px; padding:0.7rem 1rem; margin:0.3rem 0; font-size:0.88rem;">'
                            f'<span style="color:{src_color}; font-weight:600;">{edge.get("source","")}</span>'
                            f'<span style="color:#6B7A9B; margin:0 0.7rem;">──{edge.get("relation","")}──▶</span>'
                            f'<span style="color:{tgt_color}; font-weight:600;">{edge.get("target","")}</span>'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                summary = graph_data.get("summary", "")
                if summary:
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("**AI Insight:**")
                    st.markdown(f'<div class="chat-ai">{summary}</div>', unsafe_allow_html=True)
            else:
                st.warning("Enter a topic to map.")


# ──────────────────────────────────────────────────────────────────────────────
# TAB 4: How to Use
# ──────────────────────────────────────────────────────────────────────────────
with tab4:
    st.markdown("### Getting Started")
    steps = [
        ("1. Add your OpenAI API key", "Paste your sk-... key in the sidebar. It's only used for AI queries and never stored."),
        ("2. Load documents", "Click **⚡ Load Samples** to try with built-in industrial docs, or upload your own PDFs/TXTs."),
        ("3. Ask questions", "Use the **Knowledge Copilot** tab to ask anything — maintenance procedures, safety rules, equipment specs."),
        ("4. Check compliance", "Use the **Compliance Checker** to audit your documents against Factory Act, OISD, or custom regulations."),
        ("5. Explore relationships", "Use the **Knowledge Graph** to visualise how equipment, procedures, and hazards connect."),
    ]
    for title, desc in steps:
        st.markdown(f"""
        <div class="metric-card" style="margin-bottom:0.8rem;">
            <div style="font-weight:600; color:#4DFFA0; margin-bottom:0.3rem;">{title}</div>
            <div style="color:#C8D0E8; font-size:0.9rem;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### What documents work best?")
    doc_types = [
        ("📋 Maintenance Procedures", "SOPs, work instructions, PM schedules"),
        ("🛡️ Safety Manuals", "HSE procedures, emergency response plans, MSDS sheets"),
        ("📐 Equipment Manuals", "OEM manuals, technical specs, P&ID descriptions"),
        ("📊 Inspection Records", "Audit reports, inspection checklists, NCR reports"),
        ("📜 Regulatory Docs", "Factory Act, OISD standards, PESO regulations"),
    ]
    col1, col2 = st.columns(2)
    for i, (dtype, desc) in enumerate(doc_types):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-weight:600; color:#E8EAF0;">{dtype}</div>
                <div style="color:#6B7A9B; font-size:0.85rem;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)