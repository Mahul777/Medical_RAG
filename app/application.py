# app\application.py

# Flask
from flask import Flask, request, render_template, session, redirect, url_for

# app\components\retireval9.py
from app.components.retireval9 import create_retrieval_chain

# load_dotenv()
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get the HF_TOKEN from environment variables
HF_TOKEN = os.environ.get("HF_TOKEN")

# Initialize Flask app
app = Flask(__name__, template_folder='app/template')  # Correct directory
app.secret_key = os.urandom(24)  # You should set a secret key for secure sessions

# Register the custom Jinja2 filter for nl2br
from markupsafe import Markup

def nl2br(value):
    return Markup(value.replace("\n", "<br>\n"))

app.jinja_env.filters['nl2br'] = nl2br

# Home route for the chatbot
@app.route("/", methods=["GET", "POST"])
def index():
    # Initialize the session
    if "messages" not in session:
        session["messages"] = []
    
    # Handle user query
    if request.method == "POST":
        user_input = request.form.get("prompt")
        
        if user_input:
            # Save user input to session
            messages = session["messages"]
            messages.append({"role": "user", "content": user_input})
            session["messages"] = messages

            try:
                # Create QA chain
                qa_chain = create_retrieval_chain()
                # If qa_chain is None
                if qa_chain is None:
                    raise Exception("QA chain could not be created (LLM or VectorStore issue)")

                # Invoke the QA chain and get the response
                response = qa_chain.invoke({"query": user_input})
                result = response.get("result", "No response")

                # Add assistant's response to messages
                messages.append({"role": "assistant", "content": result})
                session["messages"] = messages

            except Exception as e:
                error_msg = f"Error: {str(e)}"
                # Show error in the UI
                return render_template("index.html", messages=session["messages"], error=error_msg)
        
        # Redirect to the same page
        return redirect(url_for("index"))

    return render_template("index.html", messages=session.get("messages", []))


# Route to clear the chat history
@app.route("/clear")
def clear():
    session.pop("messages", None)
    # Redirect to the same page
    return redirect(url_for("index"))

# Run the Flask app
if __name__ == "__main__":
    # Debug=True: It means that the server will be restarted automatically if the code changes
    # use_reloader=False: It means that the server will not be restarted automatically if the code changes
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)