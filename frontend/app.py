import streamlit as st
from pathlib import Path

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Archita Garg | AI Portfolio",
    page_icon="🤖",
    layout="wide",
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    from pathlib import Path

    BASE_DIR = Path(__file__).parent
    image_path = BASE_DIR / "src" / "assets" / "profile.jpeg"

    if image_path.exists():
        st.image(str(image_path), width=180)
    else:
        st.warning("Profile image not found.")
    st.title("Archita Garg")
    st.write("🎓 B.Tech Computer Science")
    st.write("🤖 AI & Python Developer")

    st.divider()

    st.subheader("📬 Contact")

    st.markdown("📧 **Email**")
    st.markdown("architagarg02@gmail.com")

    st.markdown("💻 **GitHub**")
    st.markdown("https://github.com/archita-garg02")

    st.markdown("🔗 **LinkedIn**")
    st.markdown("https://linkedin.com/in/your-linkedin")

    st.divider()

    # Resume Download Button
    resume_path = Path("assets/resume.pdf")

    if resume_path.exists():
        with open(resume_path, "rb") as pdf:
            st.download_button(
                label="📄 Download Resume",
                data=pdf,
                file_name="Archita_Garg_Resume.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
    else:
        st.warning("Resume not found.")

    st.divider()

    st.subheader("🧭 Navigation")

    page = st.radio(
        "",
        [
            "🏠 Home",
            "💼 Projects",
            "🛠 Skills",
            "📚 Experience",
            "🏆 Certificates",
            "📞 Contact",
            "🤖 AI Assistant",
        ],
        label_visibility="collapsed",
    )

# -----------------------------
# Main Page
# -----------------------------
st.title(page)

if page == "🏠 Home":
    st.write("Welcome to my AI Portfolio!")

elif page == "💼 Projects":
    st.write("Projects will appear here.")

elif page == "🛠 Skills":
    st.write("Skills will appear here.")

elif page == "📚 Experience":
    st.write("Experience will appear here.")

elif page == "🏆 Certificates":
    st.write("Certificates will appear here.")

elif page == "📞 Contact":
    st.write("Contact information.")

elif page == "🤖 AI Assistant":
    st.write("Chat with my AI assistant.")