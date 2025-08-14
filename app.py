import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Catholic Sacramentals", layout="wide")

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "sacramentals.json"

@st.cache_data
def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    st.title("📿 Catholic Sacramentals")
    st.write("Minimal, working app with search + category filter (with **All**).")

    items = load_data()

    # Categories
    categories = ["All"] + sorted({it["category"] for it in items})

    # Controls
    col1, col2 = st.columns([2,3])
    with col1:
        query = st.text_input("Search (name or description)", "")
    with col2:
        selected = st.radio("Category", categories, index=0, horizontal=True)

    # Filter logic
    q = query.lower().strip()
    def match(it):
        if selected != "All" and it["category"] != selected:
            return False
        if not q:
            return True
        return q in it["name"].lower() or q in it["description"].lower()

    filtered = [it for it in items if match(it)]
    st.caption(f"Showing {len(filtered)} of {len(items)}")

    # Grid
    cols = st.columns(3)
    for i, it in enumerate(filtered):
        with cols[i % 3]:
            img_path = BASE_DIR / it["image"]
            if img_path.exists():
                st.image(str(img_path), use_container_width=True)
            else:
                st.info("Image not found")
            st.subheader(it["name"])
            row = st.columns([1,5])
            icon_path = BASE_DIR / it["icon"]
            with row[0]:
                if icon_path.exists():
                    st.image(str(icon_path), use_container_width=True)
            with row[1]:
                st.caption(it["category"])
            st.write(it["description"])

if __name__ == "__main__":
    main()
