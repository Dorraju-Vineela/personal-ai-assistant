import streamlit as st
from assistant.logic import AIAssistant

def set_background():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #232526 0%, #414345 100%);
            color: #fff;
        }
        label[for="Enter your API key:"] {
            color: #fff !important;
        }
        .stTextInput>div>div>input {
            background-color: #222;
            color: #fff;
        }
        div[data-testid="stTextInput"] label {
            color: #fff !important;
        }
        /* Adjusted button CSS for visibility */
        button[data-testid="stButton"] > div > p {
            color: #fff !important; /* Forces the text to be white */
        }
        div.stButton > button {
            color: #fff !important;
            background-color: #000000 !important;
            border: 1px solid #fff !important;
        }
        div.stButton > button:hover {
            color: #fff !important;
            background-color: #1F51FF !important;
            border: 1px solid #1F51FF !important;
        }
    .stAlert {
        background-color: #FFFFFF; /* light pink background */
        color: #b30000; /* dark red text */
        border: 1px solid #b30000;
        border-radius: 8px;
    }
      /* Change focus color for text input (password field included) */
    div[data-baseweb="input"] > div {
        border: 1px solid #ccc;   /* normal state */
        border-radius: 8px;
    }
    
    /* When focused (clicked) */
    div[data-baseweb="input"]:focus-within {
        border: 2px solid #1E90FF !important;  /* blue border */
        box-shadow: 0 0 8px rgba(30, 144, 255, 0.6); /* blue glow */
    }

    /* Optional: prevent Streamlit error red background */
    div[data-baseweb="input"].stTextInput {
        background-color: white !important;
    }
        </style>
        """,
        unsafe_allow_html=True
    )

def main():
    set_background() # Make sure this is the very first call
    st.title("🤖 Personal AI Assistant")
    st.write("Hi, I am your personal chatbot with an Interactive Chain Model.")
    
    if "api_key" not in st.session_state:
        api_key_input = st.text_input("Enter your API key:", type="password")
        if st.button("Submit"):
            if api_key_input== 123456789:
                st.session_state.api_key = api_key_input
                st.success("API key accepted. You can now interact with the assistant.")
                st.experimental_rerun()  # Rerun to clear the key input screen
            else:
                st.error("Please enter a valid API key.")
        return

    # ...existing code for chat...

if __name__ == "__main__":
    main()