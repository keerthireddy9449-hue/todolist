import streamlit as st
import base64

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="To-Do List",
    page_icon="📝",
    layout="centered"
)

# -------------------- Function to Load GIF --------------------
def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

gif = get_base64("background.gif")  # Your GIF file

# -------------------- CSS --------------------
st.markdown(
    f"""
    <style>

    .stApp {{
        background: url("data:image/gif;base64,{gif}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* Make all text white */
    .stApp * {{
        color: white !important;
    }}

    /* Glass effect */
    .main {{
        background: rgba(0,0,0,0.25);
        border-radius: 15px;
    }}

    /* Input box */
    .stTextInput input {{
        background-color: rgba(255,255,255,0.15);
        color: white !important;
        border: 2px solid white;
        border-radius: 10px;
    }}

    .stTextInput input::placeholder {{
        color: #f5f5f5 !important;
    }}

    /* Buttons */
    .stButton > button {{
        background-color: #ff69b4;
        color: white !important;
        border-radius: 10px;
        border: none;
        font-size: 18px;
        font-weight: bold;
        width: 100%;
    }}

    .stButton > button:hover {{
        background-color: #ff1493;
        transform: scale(1.03);
    }}

    h1 {{
        text-align: center;
        text-shadow: 2px 2px 5px black;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Title --------------------
st.title("📝✨ To-Do List")

st.write("### 📋 Stay Organized & Productive!")

# -------------------- Session State --------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# -------------------- Task Input --------------------
task = st.text_input("✍️ Enter your task")

# -------------------- Add Task --------------------
if st.button("➕ Add Task"):
    if task.strip():
        st.session_state.tasks.append(task)
        st.success("🎉 Task Added Successfully!")
    else:
        st.warning("⚠️ Please enter a task.")

st.write("---")

# -------------------- Display Tasks --------------------
st.subheader("✅ My Tasks")

if len(st.session_state.tasks) == 0:
    st.info("🌸 No tasks available. Add one!")

for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([5, 1])

    with col1:
        st.write(f"✅ {task}")

    with col2:
        if st.button("🗑️", key=i):
            st.session_state.tasks.pop(i)
            st.rerun()

st.write("---")
st.markdown(
    "<h3 style='text-align:center;'>💖 Made with Streamlit 💖</h3>",
    unsafe_allow_html=True
)