import streamlit as st

st.set_page_config(page_title="Main & Sub-Things Demo", layout="wide")
st.title("Main Thing & Sub-Things in Streamlit")

# 1. Initialize main data structure once in session_state
if "projects" not in st.session_state:
    st.session_state.projects = {
        "Hackathon Team": {
            "people": ["Aarav", "Sita"],
            "tasks": ["Set up repo", "Build demo UI"],
        }
    }

# 2. Sidebar: Create a new "Main Thing" (e.g., a team, event, or bill)
with st.sidebar:
    st.header("Create Main Item")
    new_main = st.text_input("New group / project name")
    if st.button("Add Main Item"):
        name = new_main.strip()
        if name and name not in st.session_state.projects:
            st.session_state.projects[name] = {"people": [], "tasks": []}
            st.success(f"Added '{name}'")
        elif name in st.session_state.projects:
            st.warning("Already exists.")

# 3. Pick which "Main Thing" to work on
main_names = list(st.session_state.projects.keys())
selected_main = st.selectbox("Select Main Item", main_names)
current = st.session_state.projects[selected_main]

st.divider()
st.subheader(f"Inside: {selected_main}")

col1, col2 = st.columns(2)

# 4. Sub-thing A: Add & list People under this Main Thing
with col1:
    st.markdown("### People")
    person_name = st.text_input("Add person", key=f"person_input_{selected_main}")
    if st.button("Add Person", key=f"add_person_{selected_main}"):
        if person_name.strip():
            current["people"].append(person_name.strip())

    if current["people"]:
        for idx, person in enumerate(current["people"], start=1):
            st.write(f"{idx}. {person}")
    else:
        st.caption("No people added yet.")

# 5. Sub-thing B: Add & list Sub-Items / Tasks under this Main Thing
with col2:
    st.markdown("### Sub-Items / Tasks")
    assigned_to = st.selectbox(
        "Assign to person",
        ["Unassigned"] + current["people"],
        key=f"assign_{selected_main}",
    )
    sub_item = st.text_input("New sub-item", key=f"sub_input_{selected_main}")
    if st.button("Add Sub-Item", key=f"add_sub_{selected_main}"):
        if sub_item.strip():
            current["tasks"].append({"title": sub_item.strip(), "owner": assigned_to})

    for task in current["tasks"]:
        with st.expander(f"{task['title']} — ({task['owner']})"):
            st.write(f"Main item: **{selected_main}**")
            st.write(f"Assigned to: **{task['owner']}**")
