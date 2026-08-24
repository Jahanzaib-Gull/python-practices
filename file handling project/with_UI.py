import streamlit as st
from pathlib import Path
from datetime import datetime

# ----------------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="FileHub | File Handling System",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded",
)

WORKSPACE = Path("workspace")
WORKSPACE.mkdir(exist_ok=True)

# ----------------------------------------------------------------------------
# STYLES
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}

        .stApp {
            background: linear-gradient(180deg, #0f1117 0%, #14161f 100%);
        }

        .hero {
            padding: 2.2rem 2rem;
            border-radius: 18px;
            background: linear-gradient(120deg, #6C5CE7 0%, #00B4D8 100%);
            margin-bottom: 1.6rem;
            box-shadow: 0 10px 30px rgba(108, 92, 231, 0.25);
        }
        .hero h1 {
            color: white;
            font-size: 2.1rem;
            margin: 0;
            font-weight: 800;
            letter-spacing: -0.5px;
        }
        .hero p {
            color: rgba(255,255,255,0.9);
            margin-top: 0.4rem;
            font-size: 1rem;
        }

        .card {
            background: #1b1e29;
            border: 1px solid #2a2e3d;
            border-radius: 16px;
            padding: 1.6rem;
            margin-bottom: 1rem;
        }

        .stat-box {
            background: #1b1e29;
            border: 1px solid #2a2e3d;
            border-radius: 14px;
            padding: 1rem 1.2rem;
            text-align: center;
        }
        .stat-box h2 {
            color: #00B4D8;
            margin: 0;
            font-size: 1.8rem;
        }
        .stat-box p {
            color: #9aa0ae;
            margin: 0;
            font-size: 0.85rem;
        }

        div.stButton > button {
            border-radius: 10px;
            border: none;
            background: linear-gradient(120deg, #6C5CE7, #00B4D8);
            color: white;
            font-weight: 600;
            padding: 0.55rem 1.2rem;
            transition: 0.2s;
        }
        div.stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(0, 180, 216, 0.35);
        }

        section[data-testid="stSidebar"] {
            background: #14161f;
            border-right: 1px solid #2a2e3d;
        }

        .file-row {
            background: #1b1e29;
            border: 1px solid #2a2e3d;
            border-radius: 10px;
            padding: 0.6rem 1rem;
            margin-bottom: 0.5rem;
            font-family: monospace;
            color: #d3d6de;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# HERO HEADER
# ----------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>📁 FileHub</h1>
        <p>A clean CRUD interface for creating, reading, updating and deleting files — built with Python & Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# STATS ROW
# ----------------------------------------------------------------------------
files = sorted([f for f in WORKSPACE.iterdir() if f.is_file()])
total_size = sum(f.stat().st_size for f in files)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f'<div class="stat-box"><h2>{len(files)}</h2><p>Total Files</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="stat-box"><h2>{total_size}</h2><p>Total Bytes</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="stat-box"><h2>{WORKSPACE.resolve().name}/</h2><p>Workspace Folder</p></div>', unsafe_allow_html=True)

st.write("")

# ----------------------------------------------------------------------------
# SIDEBAR NAV
# ----------------------------------------------------------------------------
st.sidebar.markdown("### ⚙️ Operations")
action = st.sidebar.radio(
    "Choose an action",
    ["Create", "Read", "Update", "Delete", "Browse Files"],
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.caption("All files are created inside the local `workspace/` folder for safety.")

# ----------------------------------------------------------------------------
# HELPERS
# ----------------------------------------------------------------------------
def safe_path(name: str) -> Path:
    """Keep every file operation confined to the workspace folder."""
    return WORKSPACE / Path(name).name


# ----------------------------------------------------------------------------
# CREATE
# ----------------------------------------------------------------------------
if action == "Create":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📝 Create a new file")

    name = st.text_input("File name", placeholder="e.g. notes.txt")
    content = st.text_area("File content", placeholder="Type what you want to write...", height=180)

    if st.button("Create File"):
        if not name.strip():
            st.error("Please enter a file name.")
        else:
            path = safe_path(name)
            if path.exists():
                st.error(f"⚠️ A file named **{path.name}** already exists.")
            else:
                path.write_text(content)
                st.success(f"✅ File **{path.name}** created successfully!")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# READ
# ----------------------------------------------------------------------------
elif action == "Read":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📖 Read a file")

    if not files:
        st.info("No files in the workspace yet. Create one first!")
    else:
        chosen = st.selectbox("Select a file", [f.name for f in files])
        if chosen:
            path = safe_path(chosen)
            content = path.read_text()
            st.text_area("File content", content, height=250, disabled=True)
            st.download_button("⬇️ Download this file", content, file_name=path.name)
            meta = path.stat()
            st.caption(f"Size: {meta.st_size} bytes • Last modified: {datetime.fromtimestamp(meta.st_mtime):%Y-%m-%d %H:%M:%S}")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# UPDATE
# ----------------------------------------------------------------------------
elif action == "Update":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✏️ Update a file")

    if not files:
        st.info("No files in the workspace yet. Create one first!")
    else:
        chosen = st.selectbox("Select a file", [f.name for f in files])
        op = st.radio("Choose operation", ["Rename", "Append", "Overwrite"], horizontal=True)
        path = safe_path(chosen)

        if op == "Rename":
            new_name = st.text_input("New file name")
            if st.button("Rename File"):
                new_path = safe_path(new_name)
                if not new_name.strip():
                    st.error("Please enter a new name.")
                elif new_path.exists():
                    st.error(f"⚠️ A file named **{new_path.name}** already exists.")
                else:
                    path.rename(new_path)
                    st.success(f"✅ Renamed to **{new_path.name}**")
                    st.rerun()

        elif op == "Append":
            extra = st.text_area("Text to append", height=140)
            if st.button("Append"):
                with open(path, "a") as f:
                    f.write(" " + extra)
                st.success(f"✅ Appended text to **{path.name}**")

        elif op == "Overwrite":
            new_content = st.text_area("New content (replaces the old content)", height=180)
            if st.button("Overwrite"):
                path.write_text(new_content)
                st.success(f"✅ Overwrote **{path.name}**")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# DELETE
# ----------------------------------------------------------------------------
elif action == "Delete":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🗑️ Delete a file")

    if not files:
        st.info("No files in the workspace yet. Create one first!")
    else:
        chosen = st.selectbox("Select a file to delete", [f.name for f in files])
        st.warning("This action cannot be undone.")
        confirm = st.checkbox(f"I confirm I want to delete **{chosen}**")
        if st.button("Delete File", disabled=not confirm):
            safe_path(chosen).unlink()
            st.success(f"✅ Deleted **{chosen}**")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# BROWSE
# ----------------------------------------------------------------------------
elif action == "Browse Files":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🗂️ Workspace files")

    if not files:
        st.info("No files in the workspace yet. Create one first!")
    else:
        for f in files:
            meta = f.stat()
            st.markdown(
                f'<div class="file-row">📄 {f.name} &nbsp;&nbsp;|&nbsp;&nbsp; {meta.st_size} bytes '
                f'&nbsp;&nbsp;|&nbsp;&nbsp; {datetime.fromtimestamp(meta.st_mtime):%Y-%m-%d %H:%M:%S}</div>',
                unsafe_allow_html=True,
            )
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div style="text-align:center; color:#5c6270; margin-top:2rem; font-size:0.85rem;">
        Built with ❤️ using Python & Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)