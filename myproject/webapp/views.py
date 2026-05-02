from django.shortcuts import render, redirect
from webapp.models import Book
# Create your views here.
def add_book(request):
    if request.method == 'POST':
        payload = request.POST
        sent_title = payload.get('title')
        sent_author = payload.get('author')
        sent_published_date = payload.get('published_date')
        sent_isbn = payload.get('isbn')
        sent_summary = payload.get('summary')

        new_book = Book()
        new_book.title = sent_title
        new_book.author = sent_author
        new_book.published_date = sent_published_date
        new_book.isbn = sent_isbn
        new_book.summary = sent_summary
        new_book.save()
        return redirect('book_list')
    return render(request, 'add_book.html')


def book_list(request):
    all_books = Book.objects.all()
    return render(request, 'book_list.html', {'books': all_books})

def book_detail(request):
    return render(request, 'book_detail.html')