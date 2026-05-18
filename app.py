from flask import Flask, render_template, request
from groq import Groq
from dotenv import load_dotenv
import markdown
import os

# Load .env
load_dotenv()

# Get API Key
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq Client
client = Groq(api_key=api_key)

# Flask App
app = Flask(__name__)

# Home Page
@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    user_input = ""

    if request.method == "POST":

        # Get User Input
        user_input = request.form["question"]

        # Send to LLM
        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[

                {
                    "role": "system",
                    "content": """
                    You are Kewnewell GPT.

                    Give clean and professional responses.

                    Rules:
                    - Use simple headings
                    - Use neat bullet points
                    - Use short paragraphs
                    - Avoid markdown symbols like ** ##
                    - Keep answers readable
                    """
                },

                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        # Raw Response
        raw_answer = response.choices[0].message.content

        # Convert Markdown to HTML
        answer = markdown.markdown(raw_answer)

    return render_template(
        "index.html",
        output=answer,
        user_input=user_input
    )

# Run Flask
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)