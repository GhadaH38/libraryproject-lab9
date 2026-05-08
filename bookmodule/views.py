from django.shortcuts import render
from django.db.models import Sum, Count, Avg, Min, Max, F, FloatField, ExpressionWrapper, Q, OuterRef, Subquery
from usermodule.models import Publisher, Author, Book


def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def about(request):
    return render(request, "bookmodule/aboutus.html")


def viewbook(request, bookId):
    book = {
        "id": bookId,
        "title": "Python Programming",
        "author": "John Doe",
        "description": "This is a sample book description."
    }
    return render(request, "bookmodule/show.html", {"book": book})


def links_view(request):
    return render(request, "bookmodule/links.html")


def formatting_view(request):
    return render(request, "bookmodule/formatting.html")


def listing_view(request):
    return render(request, "bookmodule/listing.html")


def tables_view(request):
    return render(request, "bookmodule/tables.html")


def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]


def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, "bookmodule/search.html")

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def complex_query(request):
    mybooks = Book.objects.filter(
        author__isnull=False
    ).filter(
        title__icontains='and'
    ).filter(
        edition__gte=2
    ).exclude(
        price__lte=100
    )[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')



def lab8_task1(request):
    books = Book.objects.filter(price__lte=80)
    return render(request, 'bookmodule/lab8_task1.html', {'books': books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task2.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) & ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task3.html', {'books': books})

def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/lab8_task4.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        count=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})

def lab8_task6(request):
    books = Book.objects.exclude(price__lt=50)
    return render(request, 'bookmodule/lab8_task6.html', {'books': books})

def lab8_task7(request):
    data = Student.objects.values('address__city').annotate(count=Count('id'))
    return render(request, 'bookmodule/lab8_task7.html', {'data': data})

def lab9_task1(request):
    total_quantity = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1

    books = Book.objects.annotate(
        availability_percentage=ExpressionWrapper(
            F('quantity') * 100.0 / total_quantity,
            output_field=FloatField()
        )
    )

    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books,
        'total_quantity': total_quantity
    })


def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('books__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html', {
        'publishers': publishers
    })


def lab9_task3(request):
    oldest_book_title = Book.objects.filter(
        publisher=OuterRef('pk')
    ).order_by('pubdate').values('title')[:1]

    oldest_book_date = Book.objects.filter(
        publisher=OuterRef('pk')
    ).order_by('pubdate').values('pubdate')[:1]

    publishers = Publisher.objects.annotate(
        oldest_book_title=Subquery(oldest_book_title),
        oldest_book_date=Subquery(oldest_book_date)
    )

    return render(request, 'bookmodule/lab9_task3.html', {
        'publishers': publishers
    })


def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('books__price'),
        min_price=Min('books__price'),
        max_price=Max('books__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {
        'publishers': publishers
    })


def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_count=Count('books', filter=Q(books__rating__gte=4)),
        total_quantity=Sum('books__quantity', filter=Q(books__rating__gte=4))
    )

    return render(request, 'bookmodule/lab9_task5.html', {
        'publishers': publishers
    })


def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'books',
            filter=Q(books__price__gt=50) & Q(books__quantity__lt=5) & Q(books__quantity__gte=1)
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {
        'publishers': publishers
    })

def lab10_part1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_part1_listbooks.html', {'books': books})

