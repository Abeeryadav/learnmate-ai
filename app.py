import streamlit as st
import os
from dotenv import load_dotenv
import os
load_dotenv()
LOGO_PATH = "assets/logo.png"
from datetime import datetime, timedelta
from pdf_service import extract_text_from_pdf
from ai_service import (
    summarize_text,
    ask_pdf,
    generate_quiz,
    generate_flashcards,
    generate_notes,
    generate_study_plan
)
from auth import register_user, login_user
from database import (
    save_document,
    get_documents,
    get_document_count,
    delete_document,
    save_history,
    get_history,
    clear_history,
    get_notes_count,
    get_flashcards_count,
    get_quizzes_count,
    get_notes,
    get_flashcards,
    get_quizzes,
    delete_quiz,
    delete_note,
    delete_flashcard,
    save_note,
    save_flashcard,
    save_quiz,
    get_last_document,
    get_last_activity,
)

# ---------------- SESSION ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# Ensure 'page' is always defined to avoid NameError when checking elifs later
page = ""

# ---------------- PAGE ----------------

st.set_page_config(
    page_title="LearnMate AI",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- DASHBOARD ----------------

if st.session_state.logged_in:

    username = st.session_state.username

    page = st.sidebar.radio(
        "📂 Navigation",
       [
        "🏠 Home",
        "📊 Dashboard",
        "📄 Documents",
        "📝 Saved Notes",
        "🧠 Saved Flashcards",
        "❓ Saved Quizzes",
        "🤖 AI Tools",
        "📜 History",
        "⚙️ Settings",
 ]
    )

    # ---------- AI DASHBOARD ----------
    if page == "🏠 Home":

        st.title("📄 LearnMate AI")

        st.info("""
🚀 Upload PDFs and instantly generate:

• Summaries

• Notes

• Flashcards

• Quizzes

• Study Plans

• AI Q&A

All in one powerful platform to supercharge your learning!
""")

        st.divider()

        st.subheader("✨ Key Features")

        col1, col2 = st.columns(2)

        with col1:
            st.success("📄 Smart PDF Summaries")
            st.success("📝 Auto Notes Generation")
            st.success("🧠 Flashcards Creation")

        with col2:
            st.success("❓ Quiz Generation")
            st.success("📅 Study Plans")
            st.success("💬 Ask Questions About PDFs")
    elif page == "📊 Dashboard":
        st.title("📊 AI Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "📄 PDFs Uploaded",
                get_document_count(username)
            )

        with col2:
            st.metric(
                "📝 Notes",
                get_notes_count(username)
            )

        with col3:
            st.metric(
                "🧠 Flashcards",
                get_flashcards_count(username)
            )

        with col4:
            st.metric(
                "❓ Quizzes",
                get_quizzes_count(username)
            )

        st.divider()

        # -------- ACTIVITY CARDS --------

        col1, col2 = st.columns(2)

        with col1:
            st.info(
                f"📄 Last PDF: {get_last_document(username)}"
            )

        with col2:
            st.info(
                f"🕒 Last Activity: {get_last_activity(username)}"
            )

        st.success(
            f"Welcome {username}"
        )

        st.divider()

    elif page == "📄 Documents":
        st.write("DOCUMENTS PAGE LOADED")

        st.subheader("📂 Recent Documents")

        os.makedirs(
            "uploads",
            exist_ok=True
        )

        uploaded_file = st.file_uploader(
            "Upload a PDF",
            type=["pdf"]
        )

        if uploaded_file is not None:
            filepath = os.path.join(
                "uploads",
                uploaded_file.name
            )

            existing_docs = [
                doc[0]
                for doc in get_documents(username)
            ]

            if uploaded_file.name not in existing_docs:
                with open(filepath, "wb") as f:
                    f.write(
                        uploaded_file.getbuffer()
                    )

                save_document(
                    username,
                    uploaded_file.name
                )
    
                st.success(
                    "PDF Uploaded Successfully"
                )

        documents = get_documents(username)

        if documents:
            for doc in documents:
                st.subheader(f"📄 {doc[0]}")
                if st.button(
                    "🗑️",
                    key=f"delete_{doc[0]}"
                ):
                    delete_document(
                        username,
                        doc[0]
                    )

                    filepath = os.path.join(
                        "uploads",
                        doc[0]
                    )

                    if os.path.exists(filepath):
                        os.remove(filepath)

                    st.rerun()

                filepath = os.path.join(
                    "uploads",
                    doc[0]
                )

                text = extract_text_from_pdf(
                    filepath
                )

                # SUMMARY
                if st.button(
                    "📄 Summarize",
                    key=f"summary_{doc[0]}"
                ):
                    with st.spinner(
                        "Generating Summary..."
                    ):
                        summary = summarize_text(text)

                        save_history(
                            username,
                            doc[0],
                            "Summary Generated"
                        )

                        st.success("Summary Generated")
                        st.write(summary)
                        st.download_button( 
                        label="📥 Download Summary",
                        data=summary,
                        file_name=f"{doc[0]}_summary.txt",
                        mime="text/plain",
                        key=f"download_summary_{doc[0]}"
                    )

                # QUIZ
                if st.button(
                    "📝 Generate Quiz",
                    key=f"quiz_{doc[0]}"
                ):
                    with st.spinner("Generating Quiz..."):
                        quiz = generate_quiz(text)
                        
                        save_quiz(
                            username,
                            doc[0],
                            quiz
                        )
                        save_history(
                            username,
                            doc[0],
                            "Quiz Generated"
                        )

                        st.success("Quiz Generated Successfully")
                        st.write(quiz)
                        st.download_button(
                            label="📥 Download Quiz",
                            data=quiz,
                            file_name=f"{doc[0]}_quiz.txt",
                            mime="text/plain",
                            key=f"download_quiz_{doc[0]}"
                        )

                # FLASHCARDS
                if st.button(
                  "🃏 Generate Flashcards",
                        key=f"flash_{doc[0]}"
                    ):
                        with st.spinner("Generating Flashcards..."):
                            flashcards = generate_flashcards(text)
                            save_flashcard(
                                username,
                                doc[0],
                                flashcards
                            )
                            save_history(
                                username,
                                doc[0],
                                "Flashcards Generated"
                            )

                            st.success("Flashcards Generated")
                            st.write(flashcards)
                            st.download_button(
                            label="📥 Download Flashcards",
                            data=flashcards,
                            file_name=f"{doc[0]}_flashcards.txt",
                            mime="text/plain",
                            key=f"download_flash_{doc[0]}"
                        )
                        
                # NOTES 
                if st.button(
                        "📚 Generate Notes",
                        key=f"notes_{doc[0]}"
                    ):
                        with st.spinner(
                            "Generating Notes..."
                        ):
                            notes = generate_notes(text)
                            
                            save_note(
                                username,
                                doc[0],
                                notes
             )
                            save_history(
                                username,
                                doc[0],
                                "Notes Generated"
                            )

                            st.success(
                            "Notes Generated"
                        )

                            st.write(notes)

                            st.download_button(
                            label="📥 Download Notes",
                            data=notes,
                            file_name=f"{doc[0]}_notes.txt",
                            mime="text/plain",
                            key=f"download_notes_{doc[0]}"
                        )
                # STUDY PLAN
                if st.button(
                        "📅 Generate Study Plan",
                        key=f"plan_{doc[0]}"
                    ):
                        with st.spinner(
                            "Generating Study Plan..."
                        ):
                            plan = generate_study_plan(text)
                            save_history(
                                username,
                                doc[0],
                                "Study Plan Generated"
                            )

                            st.success(
                            "Study Plan Generated"
                        )

                            st.write(plan)

                            st.download_button(
                            label="📥 Download Study Plan",
                            data=plan,
                            file_name=f"{doc[0]}_study_plan.txt",
                            mime="text/plain",
                            key=f"download_plan_{doc[0]}"
                        )
                # ---------- CHAT ----------
                question = st.text_input(
                    "💬 Ask a question about this PDF",
                    key=f"question_{doc[0]}"
                )

                if st.button(
                    "💬 Ask PDF",
                    key=f"ask_{doc[0]}"
                ):
                        if not question.strip():
                            st.warning(
                                "Please enter a question"
                            )
                        else:
                            with st.spinner(
                                "Thinking..."
                            ):
                                answer = ask_pdf(
                                    question,
                                    text
                                )

                            st.success(
                                "Answer"
                            )
                            st.write(answer)

                st.divider()
            else:
                st.info(
                    "No documents uploaded yet."
                )

    # -------HISTORY PAGE-------
    elif page == "📜 History":

        st.title("📜 History")

        history = get_history(username)

        if history:
            for item in history:

                utc_time = datetime.strptime(
                    item[2],
                    "%Y-%m-%d %H:%M:%S"
                )

                ist_time = utc_time + timedelta(
                    hours=5,
                    minutes=30
                )

                st.info(
                    f"""
📄 File: {item[0]}

⚡ Action: {item[1]}

🕒 Time: {ist_time.strftime("%d-%m-%Y %I:%M %p")}
"""
                )
        else:
            st.warning("No history found.")
            
    # -------SAVED NOTES PAGE-------
    
    elif page == "📝 Saved Notes":

        st.title("📝 Saved Notes")

        notes = get_notes(username)

        if notes:

            for file, content in notes:

                with st.expander(f"📄 {file}"):

                    st.write(content)

                    st.download_button(
                        "⬇ Download Notes",
                        data=content,
                        file_name=f"{file}_notes.txt",
                        mime="text/plain",
                        key=f"download_note_{file}"
                    )

                    if st.button(
                        "🗑 Delete Notes",
                        key=f"delete_note_{file}"
                    ):
                        delete_note(
                            username,
                            file
                        )

                        st.success("Notes Deleted")
                        st.rerun()
        else:
            st.info("No saved notes found.")
    
    # -------SAVED FLASHCARDS PAGE-------
    
    elif page == "🧠 Saved Flashcards":

        st.title("🧠 Saved Flashcards")

        flashcards = get_flashcards(username)

        if flashcards:

            for file, content in flashcards:

                with st.expander(f"📄 {file}"):

                    st.write(content)

                    st.download_button(
                        "⬇ Download Flashcards",
                        data=content,
                        file_name=f"{file}_flashcards.txt",
                        mime="text/plain",
                        key=f"download_flashcard_{file}"
                    )

                    if st.button(
                        "🗑 Delete Flashcards",
                        key=f"delete_flashcard_{file}"
                    ):
                        delete_flashcard(
                            username,
                            file
                        )

                        st.success("Flashcards Deleted")
                        st.rerun()
        else:
            st.info("No saved flashcards found.")
            
    # -------SAVED QUIZZES PAGE-------
    
    elif page == "❓ Saved Quizzes":

        st.title("❓ Saved Quizzes")

        quizzes = get_quizzes(username)

        if quizzes:

            for file, content in quizzes:

                with st.expander(f"📄 {file}"):

                    st.write(content)

                    st.download_button(
                        "⬇ Download Quiz",
                        data=content,
                        file_name=f"{file}_quiz.txt",
                        mime="text/plain",
                        key=f"download_quiz_{file}"
                    )

                    if st.button(
                        "🗑 Delete Quiz",
                        key=f"delete_quiz_{file}"
                    ):
                        delete_quiz(
                            username,
                            file
                        )

                        st.success("Quiz Deleted")

                        st.rerun()
        else:

            st.info("No quizzes saved yet.")        
        
    # -------AI TOOLS PAGE-------
    
    elif page == "🤖 AI Tools":

        st.title("🤖 AI Tools")

        st.subheader("🚀 Available AI Features")

        st.success("📝 PDF Summarizer")
        st.success("❓ Quiz Generator")
        st.success("🧠 Flashcard Generator")
        st.success("📚 Notes Generator")
        st.success("📅 Study Plan Generator")
        st.success("💬 Ask PDF Chat")

        st.divider()

        st.subheader("📊 AI Usage Analytics")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "📄 PDFs",
                get_document_count(username)
            )

        with col2:
            st.metric(
                "📝 Notes",
                get_notes_count(username)
            )

        with col3:
            st.metric(
                "🧠 Flashcards",
                get_flashcards_count(username)
            )

        with col4:
            st.metric(
                "❓ Quizzes",
                get_quizzes_count(username)
            )

        st.divider()

        st.info(
            "This AI system can summarize PDFs, generate notes, quizzes, flashcards, study plans, and answer questions from uploaded documents."
        )
    
    # -------SETTINGS PAGE-------
    
    elif page == "⚙️ Settings":

        st.title("⚙️ Settings")

        st.subheader("👤 Account Information")

        st.info(f"Logged in as: {username}")

        st.divider()

        st.subheader("📊 Account Statistics")

        st.metric(
            "📄 Uploaded PDFs",
            get_document_count(username)
        )

        st.metric(
            "📜 Activity History",
            len(get_history(username))
        )

        st.divider()

        st.subheader("ℹ️ Application Information")

        st.success("Application: LearnMate AI")

        st.success("Version: 1.0")

        st.success("Database: SQLite")

        st.success("AI Model: Groq API")

        st.success("Framework: Streamlit")

        st.divider()

        st.subheader("🛡️ Account Actions")

        if st.button("🗑️ Clear History"):

            clear_history(username)

            st.success(
                "History cleared successfully!"
            )

            st.rerun()
            
        st.divider()

        st.subheader("🚪 Logout")

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()
        
# ---------------- LOGIN / REGISTER ----------------

else:

    tab1, tab2 = st.tabs(
        ["🔐 Login", "📝 Register"]
    )
    
    #footer
    st.markdown("---")
    st.caption("LearnMate AI © 2026")

    # ---------- REGISTER ---------- #

    with tab2:

        st.subheader(
            "Create Account"
        )

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Register"):
            try:
                register_user(
                    username,
                    password
                )
                st.success(
                    "Account Created Successfully"
                )
            except Exception:
                st.error(
                    "Username Already Exists"
                )

    # ---------- LOGIN ---------- #

    with tab1:
        col1, col2, col3 = st.columns([2,2,1])

        with col2:
            st.image(
                LOGO_PATH,
                width=250
            )

            st.markdown(
                """
                <h1 style='text-align:center;font-size:48px;'>
                LearnMate AI🔮
                </h1>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                """
                <p style='text-align:center;color:#9CA3AF;font-size:18px;'>
                The Advanced Learning Assistant
                </p>
                """,
                unsafe_allow_html=True
            )

            st.divider()

            st.subheader(
                "🔐 Login"
            )

            username = st.text_input(
                "👤 Username"
            )

            password = st.text_input(
                "🔑 Password",
                type="password"
            )

            if st.button(
                "🚀 Login",
                use_container_width=True
            ):
                if login_user(
                    username,
                    password
                ):
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error(
                        "Invalid Credentials"
                    )
