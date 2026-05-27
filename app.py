import streamlit as st
from pathlib import Path
import os
import time

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileVault — File Manager",
    page_icon="🗂️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── Global CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e4dc !important;
    font-family: 'DM Mono', monospace !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 50% at 20% -10%, rgba(99,60,180,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 100%, rgba(20,180,140,0.12) 0%, transparent 60%),
        #0a0a0f !important;
    min-height: 100vh;
}

[data-testid="stHeader"], header { background: transparent !important; }
[data-testid="stSidebar"] { display: none; }

/* ── Block Container ── */
.block-container {
    max-width: 740px !important;
    padding: 2.5rem 2rem 4rem !important;
}

/* ── Hero Header ── */
.hero {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 0.3rem;
    padding: 2.4rem 0 2rem;
    border-bottom: 1px solid rgba(255,255,255,0.07);
    margin-bottom: 2.4rem;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.22em;
    color: #14b48c;
    text-transform: uppercase;
    font-weight: 500;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.6rem, 7vw, 3.6rem);
    font-weight: 800;
    line-height: 1.0;
    color: #f0ece3;
    letter-spacing: -0.03em;
}
.hero-title span {
    background: linear-gradient(135deg, #14b48c 0%, #633cb4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    font-size: 0.8rem;
    color: rgba(232,228,220,0.45);
    letter-spacing: 0.04em;
    margin-top: 0.2rem;
}

/* ── Section Label ── */
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(232,228,220,0.35);
    margin-bottom: 1rem;
}

/* ── Operation Cards (radio replacement) ── */
.op-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.85rem;
    margin-bottom: 2.4rem;
}
.op-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    cursor: pointer;
    transition: all 0.22s ease;
    position: relative;
    overflow: hidden;
}
.op-card::before {
    content: '';
    position: absolute;
    inset: 0;
    border-radius: inherit;
    background: linear-gradient(135deg, var(--accent-a), var(--accent-b));
    opacity: 0;
    transition: opacity 0.22s ease;
}
.op-card:hover { border-color: rgba(255,255,255,0.18); transform: translateY(-2px); }
.op-card.active { border-color: var(--accent-a); }
.op-card.active::before { opacity: 0.1; }
.op-icon { font-size: 1.5rem; margin-bottom: 0.45rem; position: relative; z-index: 1; }
.op-name {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0ece3;
    position: relative;
    z-index: 1;
}
.op-desc {
    font-size: 0.68rem;
    color: rgba(232,228,220,0.4);
    margin-top: 0.2rem;
    position: relative;
    z-index: 1;
}

/* ── Input Fields ── */
[data-testid="stTextInput"] > div > div > input,
[data-testid="stTextArea"] > div > div > textarea {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e8e4dc !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.88rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s ease !important;
}
[data-testid="stTextInput"] > div > div > input:focus,
[data-testid="stTextArea"] > div > div > textarea:focus {
    border-color: #14b48c !important;
    box-shadow: 0 0 0 3px rgba(20,180,140,0.12) !important;
}

/* ── Labels ── */
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stSelectbox"] label,
[data-testid="stRadio"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: rgba(232,228,220,0.5) !important;
}

/* ── Selectbox ── */
[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e8e4dc !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.88rem !important;
}

/* ── Buttons ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #14b48c, #0d8f6e) !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.06em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 2rem !important;
    transition: all 0.2s ease !important;
    width: 100% !important;
    margin-top: 0.5rem !important;
}
[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(20,180,140,0.3) !important;
}
[data-testid="stButton"] > button:active {
    transform: translateY(0) !important;
}

/* ── Danger button ── */
.danger-btn [data-testid="stButton"] > button {
    background: linear-gradient(135deg, #e05252, #b33b3b) !important;
    box-shadow: none !important;
}
.danger-btn [data-testid="stButton"] > button:hover {
    box-shadow: 0 8px 24px rgba(224,82,82,0.3) !important;
}

/* ── Output / File Content Display ── */
.file-output {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-left: 3px solid #14b48c;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    color: #c8f5eb;
    white-space: pre-wrap;
    word-break: break-word;
    line-height: 1.7;
    margin-top: 1rem;
}
.file-output-header {
    font-size: 0.62rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #14b48c;
    margin-bottom: 0.6rem;
    font-family: 'DM Mono', monospace;
}

/* ── Alerts ── */
[data-testid="stAlert"] {
    border-radius: 10px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.82rem !important;
}

/* ── Success / Error / Info ── */
.stSuccess { background: rgba(20,180,140,0.1) !important; border-color: #14b48c !important; }
.stError   { background: rgba(224,82,82,0.1) !important;  border-color: #e05252 !important; }
.stInfo    { background: rgba(99,60,180,0.1) !important;  border-color: #633cb4 !important; }
.stWarning { background: rgba(240,160,40,0.1) !important; border-color: #f0a028 !important; }

/* ── Divider ── */
hr { border-color: rgba(255,255,255,0.07) !important; margin: 1.8rem 0 !important; }

/* ── Footer ── */
.footer {
    text-align: center;
    font-size: 0.65rem;
    letter-spacing: 0.14em;
    color: rgba(232,228,220,0.2);
    padding-top: 3rem;
    text-transform: uppercase;
}
.footer span { color: #14b48c; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(20,180,140,0.3); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)


# ─── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <span class="hero-eyebrow">⬡ Python File Manager</span>
    <div class="hero-title">File<span>Vault</span></div>
    <div class="hero-sub">Create · Read · Update · Delete — all in one place</div>
</div>
""", unsafe_allow_html=True)


# ─── Operation Selector ──────────────────────────────────────────────────────
st.markdown('<div class="section-label">Select Operation</div>', unsafe_allow_html=True)

OPERATIONS = {
    "Create": {"icon": "✦", "desc": "Create a new file", "color_a": "#14b48c", "color_b": "#0d8f6e"},
    "Read":   {"icon": "◈", "desc": "View file contents", "color_a": "#633cb4", "color_b": "#4a2a9e"},
    "Update": {"icon": "⟳", "desc": "Rename or edit file", "color_a": "#f0a028", "color_b": "#c07a10"},
    "Delete": {"icon": "⊗", "desc": "Remove a file permanently", "color_a": "#e05252", "color_b": "#b33b3b"},
}

# Session state
if "operation" not in st.session_state:
    st.session_state.operation = "Create"

cols = st.columns(4)
for i, (op, meta) in enumerate(OPERATIONS.items()):
    with cols[i]:
        is_active = st.session_state.operation == op
        active_cls = "active" if is_active else ""
        card_html = f"""
        <div class="op-card {active_cls}" style="--accent-a:{meta['color_a']};--accent-b:{meta['color_b']}">
            <div class="op-icon">{meta['icon']}</div>
            <div class="op-name">{op}</div>
            <div class="op-desc">{meta['desc']}</div>
        </div>"""
        st.markdown(card_html, unsafe_allow_html=True)
        if st.button(op, key=f"btn_{op}", use_container_width=True):
            st.session_state.operation = op
            st.rerun()

st.markdown("<hr>", unsafe_allow_html=True)

operation = st.session_state.operation


# ─── Utility ─────────────────────────────────────────────────────────────────
def safe_path(name: str) -> Path | None:
    name = name.strip()
    if not name:
        st.error("⚠ File name cannot be empty.")
        return None
    return Path(name)


# ─── CREATE ──────────────────────────────────────────────────────────────────
if operation == "Create":
    st.markdown('<div class="section-label">✦ Create File</div>', unsafe_allow_html=True)
    filename = st.text_input("File name", placeholder="e.g. notes.txt", key="c_name")
    content  = st.text_area("File content", placeholder="Type your content here…", height=160, key="c_content")

    if st.button("Create File →"):
        path = safe_path(filename)
        if path:
            if path.exists():
                st.warning(f"⚠ '{path}' already exists. Choose a different name.")
            else:
                try:
                    path.write_text(content)
                    st.success(f"✔ '{path}' created successfully!")
                    time.sleep(0.1)
                except Exception as e:
                    st.error(f"Error: {e}")


# ─── READ ─────────────────────────────────────────────────────────────────────
elif operation == "Read":
    st.markdown('<div class="section-label">◈ Read File</div>', unsafe_allow_html=True)
    filename = st.text_input("File name", placeholder="e.g. notes.txt", key="r_name")

    if st.button("Read File →"):
        path = safe_path(filename)
        if path:
            if not path.exists():
                st.error(f"✘ '{path}' does not exist.")
            else:
                try:
                    data = path.read_text()
                    size = path.stat().st_size
                    st.info(f"📄  {path.name}   •   {size} bytes")
                    st.markdown(f"""
                    <div class="file-output-header">File Contents</div>
                    <div class="file-output">{data if data else '(empty file)'}</div>
                    """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Error: {e}")


# ─── UPDATE ───────────────────────────────────────────────────────────────────
elif operation == "Update":
    st.markdown('<div class="section-label">⟳ Update File</div>', unsafe_allow_html=True)
    filename = st.text_input("File name", placeholder="e.g. notes.txt", key="u_name")

    update_mode = st.selectbox(
        "Update type",
        ["Rename file", "Append text", "Overwrite content"],
        key="u_mode"
    )

    if update_mode == "Rename file":
        new_name = st.text_input("New file name", placeholder="e.g. renamed.txt", key="u_new")
        if st.button("Rename →"):
            path = safe_path(filename)
            if path:
                if not path.exists():
                    st.error(f"✘ '{path}' does not exist.")
                else:
                    new_path = safe_path(new_name)
                    if new_path:
                        if new_path.exists():
                            st.warning(f"⚠ '{new_path}' already exists.")
                        else:
                            try:
                                path.rename(new_path)
                                st.success(f"✔ Renamed to '{new_path}'")
                            except Exception as e:
                                st.error(f"Error: {e}")

    elif update_mode == "Append text":
        extra = st.text_area("Text to append", placeholder="Content to add at end…", height=120, key="u_append")
        if st.button("Append →"):
            path = safe_path(filename)
            if path:
                if not path.exists():
                    st.error(f"✘ '{path}' does not exist.")
                else:
                    try:
                        with open(path, 'a') as f:
                            f.write(extra)
                        st.success(f"✔ Text appended to '{path}'")
                    except Exception as e:
                        st.error(f"Error: {e}")

    elif update_mode == "Overwrite content":
        new_content = st.text_area("New content", placeholder="This will replace all existing content…", height=150, key="u_overwrite")
        if st.button("Overwrite →"):
            path = safe_path(filename)
            if path:
                if not path.exists():
                    st.error(f"✘ '{path}' does not exist.")
                else:
                    try:
                        path.write_text(new_content)
                        st.success(f"✔ '{path}' overwritten successfully")
                    except Exception as e:
                        st.error(f"Error: {e}")


# ─── DELETE ───────────────────────────────────────────────────────────────────
elif operation == "Delete":
    st.markdown('<div class="section-label">⊗ Delete File</div>', unsafe_allow_html=True)
    st.warning("⚠ This action is permanent and cannot be undone.")
    filename = st.text_input("File name", placeholder="e.g. notes.txt", key="d_name")
    confirm  = st.checkbox("I confirm I want to permanently delete this file", key="d_confirm")

    with st.container():
        st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
        if st.button("Delete File →"):
            if not confirm:
                st.error("Please check the confirmation box first.")
            else:
                path = safe_path(filename)
                if path:
                    if not path.exists():
                        st.error(f"✘ '{path}' does not exist.")
                    else:
                        try:
                            os.remove(path)
                            st.success(f"✔ '{path}' deleted successfully.")
                        except Exception as e:
                            st.error(f"Error: {e}")
        st.markdown('</div>', unsafe_allow_html=True)


# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with <span>Python + Streamlit</span> &nbsp;·&nbsp; FileVault File Manager
</div>
""", unsafe_allow_html=True)