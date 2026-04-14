import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# def generate_summary(text):
#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[
#             {"role": "user", "content": f"""
#             You are given book information.

#             Description: {text}

#             Give a short and meaningful summary of the book in 3-4 lines.
#             Even if limited info is available, make a reasonable summary.
#             """}            
#         ]
#     )
def generate_summary(title, description):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""
Book Title: {title}
Description: {description}

Generate a short summary of this book.
"""
            }
        ]
    )

    return response.choices[0].message.content or "No summary generated"
def answer_question(question, books_data):
    context = "\n\n".join([
        f"Title: {b.title}\nDescription: {b.description}"
        for b in books_data
    ])

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": f"""
                You are a helpful assistant answering questions about books.

                Context:
                {context}

                Question:
                {question}

                Answer based only on the context above.
                """
            }
        ]
    )

    return response.choices[0].message.content   
    return response.choices[0].message.content  
    return response.choices[0].message.content
def classify_genre(description):
    from groq import Groq

    client = Groq()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"Classify the genre of this book in one word: {description}"
            }
        ]
    )

    return response.choices[0].message.content.strip()