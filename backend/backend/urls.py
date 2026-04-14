from django.contrib import admin
from django.urls import path
from books import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('books/', views.get_books),
    path('books/add/', views.add_book),
    path('scrape/', views.scrape_books_view),
    path('books/<int:id>/summary/', views.book_summary),
    path('ask/', views.ask_question),
    path('books/<int:id>/recommend/', views.recommend_books),
    path('books/<int:id>/genre/', views.get_genre),
]