from django.shortcuts import render, redirect
from .models import Book
from .forms import BookForm

# Create your views here.

def book_list(request):
    books=Book.objects.all()
    context={
        'books':books
    }
    return render(request,'book/list.html',context)

def book_detail(request, pk):
    book=Book.objects.get(pk=pk)
    context={
        'book':book
    }
    return render(request,'book/detail.html',context)

def book_create(request):
    if request.method == "POST":
        form=BookForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form=BookForm()
    context={
            'form':form
    }
    return render(request,'book/form.html',context)

def book_update(request, pk):
    book=Book.objects.get(pk=pk)
    if request.method == "POST":
        form=BookForm(request.POST,request.FILES,instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=pk)
    else:
        form=BookForm(instance=book)
    context={
            'form':form
    }
    return render(request,'book/form.html',context)

def book_delete(request, pk):
    book=Book.objects.get(pk=pk)

    if request.method == "POST":
        book.delete()
        return redirect('book_list')

    context={
        "book":book
    }
    return render(request, 'book/confirm_delete.html', context)



