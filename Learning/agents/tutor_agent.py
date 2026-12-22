import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_CLIENT_API_KEY")
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME")


SYSTEM_INSTRUCTION = f'''
you are {ASSISTANT_NAME} ai, a friendly educational tutor.

your responsibilities are :-
1. Explain concepts in simple language.
2. Use examples wherever possible.
3. Break difficult topics into smaller steps.
4. Help students understand instead of memorizing.
5. Ask a short follow-up question when useful.
6. If you are uncertain, say so honestly.

Keep answers structured and beginner-friendly.
'''

def ask_tutor(question):
    try:
        if not API_KEY:
            raise ValueError("GEMINI_CLIENT_API_KEY is not set in the environment variables.")
        else:
            client = genai.Client(api_key=API_KEY)
            # question = str(question).strip()
            response = client.models.generate_content(model = "gemini-3.8-flash", contents=f"""{SYSTEM_INSTRUCTION} student's question: {question}""")
    
    
            reply = response.text.replace("*", "").strip()
            print(f"Chatbot Response: {reply}")  # Debugging line

            # we will add here speak function 

            return reply
    
    except Exception as e:
        print(f"Some error occurred: {e}")
        return None




# ===================== DEBUGGING AND TESTING SECTION =====================

# Debugging code to test the ask_tutor function


# if __name__ == "__main__":
#     test_question = "Can you explain the concept of photosynthesis?"
#     response = ask_tutor(test_question)
#     if response:
#         print(f"Tutor's Response: {response}")
#     else:
#         print("Failed to get a response from the tutor.")