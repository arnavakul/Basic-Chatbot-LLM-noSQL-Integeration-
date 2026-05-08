import streamlit as st
import requests

# FastAPI Backend URL
API_URL = "http://127.0.0.1:8000/chat"

# Page configuration
st.set_page_config(
    page_title="AI Employee Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 AI Employee Chatbot")

st.markdown("""
Ask questions about employees stored in MongoDB.

### Example Questions
- Show employees above age 25
- Show employee named Arnav
- Show employees who like cricket
""")

# Session state for storing chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old chat messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "user":

            st.markdown(message["content"])

        else:

            st.subheader("Generated Mongo Query")
            st.json(message["query"])

            st.subheader(f"Results Found: {len(message['results'])}")

            if len(message["results"]) == 0:

                st.warning("No matching employees found.")

            else:

                for employee in message["results"]:

                    st.markdown("---")

                    st.write(f"Name: {employee.get('name')}")
                    st.write(f"Email: {employee.get('email')}")
                    st.write(f"Age: {employee.get('age')}")

                    hobbies = employee.get("hobbies", [])

                    st.write(f"Hobbies: {', '.join(hobbies)}")

# Chat input
user_input = st.chat_input("Ask something about employees...")

if user_input:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)

    try:

        # Send request to backend
        response = requests.post(
            API_URL,
            json={
                "message": user_input
            }
        )

        # Backend success
        if response.status_code == 200:

            data = response.json()

            query_generated = data.get("query_generated", {})
            results = data.get("results", [])

            # Store assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "query": query_generated,
                "results": results
            })

            # Display assistant response
            with st.chat_message("assistant"):

                st.subheader("Generated Mongo Query")

                st.json(query_generated)

                st.subheader(f"Results Found: {len(results)}")

                if len(results) == 0:

                    st.warning("No matching employees found.")

                else:

                    for employee in results:

                        st.markdown("---")

                        st.write(f"Name: {employee.get('name')}")
                        st.write(f"Email: {employee.get('email')}")
                        st.write(f"Age: {employee.get('age')}")

                        hobbies = employee.get("hobbies", [])

                        st.write(f"Hobbies: {', '.join(hobbies)}")

        else:

            with st.chat_message("assistant"):
                st.error(f"Backend Error: {response.status_code}")

    except Exception as e:

        with st.chat_message("assistant"):
            st.error(f"Error: {str(e)}")