import streamlit as st
from faq_data import faq_data

st.set_page_config(page_title="University Chatbot", page_icon="🎓", layout="wide")

# ---------------- CSS DESIGN ----------------
st.markdown("""
<style>

html, body, [class*="css"]  {
    font-family: 'Times New Roman', serif;
}

.header{
    background: linear-gradient(90deg,#003366,#0066cc);
    padding:35px;
    border-radius:12px;
    text-align:center;
    color:white;
}

.searchbox{
    background-color:#f5f5f5;
    padding:25px;
    border-radius:10px;
}

.examples{
    background-color:#e8f1ff;
    padding:25px;
    border-radius:10px;
}

button:hover{
    background-color:#003366 !important;
    color:white !important;
}

.disclaimer{
    text-align:center;
    font-size:12px;
    margin-top:40px;
    color:gray;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 University Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["Chatbot", "About University", "Admissions", "Programs"]
)

# ---------------- ABOUT PAGE ----------------
if page == "About University":

    st.title("About Our University")

    st.write("""
    Our university provides high quality education with modern facilities.
    We offer multiple undergraduate and postgraduate programs.
    """)

# ---------------- ADMISSIONS PAGE ----------------
elif page == "Admissions":

    st.title("Admissions")

    st.write("""
    Admission process includes:

    - Online application
    - Merit list announcement
    - Document verification
    """)

# ---------------- PROGRAMS PAGE ----------------
elif page == "Programs":

    st.title("Programs Offered")

    st.write("""
    • Computer Science  
    • Software Engineering  
    • Business Administration  
    • Electrical Engineering  
    • Mathematics  
    """)

# ---------------- CHATBOT PAGE ----------------
else:

    # Header
    st.markdown("""
    <div class="header">
    <h2>Hello! 👋</h2>
    <h1>Welcome to Our University's Chatbot</h1>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # Search Section
   

    user_input = st.text_input("Search", placeholder="Type your question here...")

    st.markdown("<h3 style='text-align:center;'>How may I help you?</h3>", unsafe_allow_html=True)

   

    

    # Example Questions
    st.markdown('<div class="examples">', unsafe_allow_html=True)

    st.subheader("Example Questions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Location of University"):
            user_input = "location"

        if st.button("Fee Structure"):
            user_input = "fee"

        if st.button("Departments"):
            user_input = "departments"

        if st.button("Scholarships"):
            user_input = "scholarships"

    with col2:

        if st.button("Faculty"):
            user_input = "faculty"

        if st.button("Seats Available"):
            user_input = "seats"

        if st.button("Merit Results"):
            user_input = "merit"

        if st.button("Help and Support"):
            user_input = "help"

    st.markdown("</div>", unsafe_allow_html=True)

    # Chatbot Answer
    if user_input:

        response = "Sorry, I couldn't find an answer."

        for keyword, answer in faq_data.items():
            if keyword in user_input.lower():
                response = answer
                break

        st.success(response)

# Disclaimer
st.markdown("""
<div class="disclaimer">
By chatting you agree to the 
<a href="https://example.com/disclaimer" target="_blank">Disclaimer</a>
</div>
""", unsafe_allow_html=True)