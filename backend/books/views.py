from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer

@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_book(request):
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)
@api_view(['GET'])
def scrape_books_view(request):
    from .scraper import scrape_books
    result = scrape_books()
    return Response({"message": result})
    
@api_view(['GET'])
def book_summary(request, id):
    from .ai import generate_summary

    try:
        book = Book.objects.get(id=id)

        if not book.description:
            return Response({"summary": "No description available"})

        summary = generate_summary(book.title, book.description)

        return Response({"summary": summary})

    except Exception as e:
        return Response({"error": str(e)})
@api_view(['POST'])
def ask_question(request):
    from .ai import answer_question

    question = request.data.get("question", "")

    # 🔥 Step 1: retrieve relevant books
    keywords = question.split()

    books = Book.objects.all()

    relevant_books = []

    for book in books:
        for word in keywords:
            if word.lower() in (book.title.lower() + book.description.lower()):
                relevant_books.append(book)
                break

    # 🔥 fallback if nothing found
    if not relevant_books:
        relevant_books = books[:3]

    # limit context
    relevant_books = relevant_books[:3]

    # 🔥 Step 2: pass ONLY relevant books to AI
    answer = answer_question(question, relevant_books)

    return Response({
        "question": question,
        "answer": answer
    })
import random

@api_view(['GET'])
def recommend_books(request, id):
    try:
        books = list(Book.objects.exclude(id=id))

        recommended = random.sample(books, min(len(books), 3))

        serializer = BookSerializer(recommended, many=True)

        return Response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)})

@api_view(['GET'])
def get_genre(request, id):
    from .ai import classify_genre

    try:
        book = Book.objects.get(id=id)
        genre = classify_genre(book.description)

        return Response({
            "title": book.title,
            "genre": genre
        })

    except Book.DoesNotExist:
        return Response({"error": "Book not found"})