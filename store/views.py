from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Book


# HOME PAGE – list available books
def home(request):
    books = Book.objects.filter(quantity__gt=0)
    return render(request, 'home.html', {'books': books})


# BOOK DETAIL PAGE – view only
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book_detail.html', {'book': book})


# BUY BOOK – POST only
@login_required
def buy_book(request, book_id):
    if request.method != "POST":
        return redirect('home')

    book = get_object_or_404(Book, id=book_id)

    if book.quantity > 0:
        book.quantity -= 1
        book.save()
        messages.success(request, "Book purchased successfully 📦")
    else:
        messages.error(request, "Book is out of stock ❌")

    return redirect('home')
