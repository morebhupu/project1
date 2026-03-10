#app.py
import streamlit as st
import pandas as pd
from datetime import datetime
from src.data_preprocessing import prepare_database, query_db
from src.llm_explainer import get_chatbot_response
from src.pipeline import run_pipeline

# 1. Page Config
st.set_page_config(page_title="ABC Retail Chatbot", page_icon="🛍️")

# 2. Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "db_ready" not in st.session_state:
    prepare_database()
    st.session_state.db_ready = True

# 3. UI Header
st.title("🛍️ ABC Retail Sales Assistant")
st.caption("Interrogate your FMCG sales data using Generative AI")

# 4. Sidebar Suggestions & Export
st.sidebar.header("💡 Suggested Queries")
suggestions = [
    "What are the top 5 selling products?",
    "Show total sales by month",
    "Which products had a promo offer?"
]
for hint in suggestions:
    if st.sidebar.button(hint):
        st.info(f"Type this in the chat: {hint}")

if st.session_state.messages:
    chat_df = pd.DataFrame(st.session_state.messages)
    csv = chat_df.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        "📥 Download Chat Report",
        data=csv,
        file_name=f"sales_report_{datetime.now().date()}.csv",
        mime="text/csv"
    )

# 5. Render previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("type") == "bar_chart":
            st.write("📊 *Visual chart rendered in original response.*")
        else:
            if isinstance(message["content"], dict):
                st.markdown(message["content"].get("content", ""))
            else:
                st.markdown(message["content"])
        if "metadata" in message:
            st.caption(message["metadata"])

# 6. Chat Input Logic
if prompt := st.chat_input("Ask about sales trends..."):
    # Display User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # --- THE FIX: Force define context_data safely ---
    context_data = "No data loaded."
    try:
        sample_df = query_db("SELECT * FROM sales LIMIT 5")
        if not sample_df.empty:
            context_data = sample_df.to_json(orient="records")
    except Exception as e:
        context_data = f"Database error: {str(e)}"

    # Process AI Response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing sales data..."):
            start = datetime.now()

            result = run_pipeline(prompt)

            if result:
                ans_dict = result
                p_time = 0.1
            else:
                ans_dict, p_time = get_chatbot_response(prompt, context_data)
            
            timestamp = datetime.now().strftime("%H:%M:%S")
            metadata = f"Processed in {p_time}s | {timestamp}"
            
            # Rendering Logic (Text vs Chart)
            if ans_dict.get("type") == "bar_chart":

                df = ans_dict["content"]

                st.bar_chart(
                    data=df,
                    x=ans_dict["x"],
                    y=ans_dict["y"]
                )

                st.success("Chart generated successfully 📊")

            else:
                st.markdown(ans_dict.get("content", "No response generated"))
                
            st.caption(metadata)
            
            # Save to history
            st.session_state.messages.append({
                "role": "assistant", 
                "content": ans_dict.get("content"), 
                "type": ans_dict.get("type", "text"),
                "metadata": metadata
            })