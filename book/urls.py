from django.urls import path
from .views import (
    BookCreateView,
    BookListView,
    BookDetailView,
    BookUpdateView,
    BookDeleteView
)

urlpatterns = [
    path('add/', BookCreateView.as_view()),
    path('list/', BookListView.as_view()),
    path('<int:pk>/', BookDetailView.as_view()),
    path('update/<int:pk>/', BookUpdateView.as_view()),
    path('delete/<int:pk>/', BookDeleteView.as_view()),
]
