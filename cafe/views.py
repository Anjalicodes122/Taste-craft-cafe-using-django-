from django.shortcuts import render, redirect
from .models import MenuItem, BookTable, Feedback

def home(request):
    menu_items = MenuItem.objects.all()
    return render(request, 'home.html', {'menu_items': menu_items})

def about(request):
    return render(request, 'about.html')

def menu(request):
    items = MenuItem.objects.all()
    return render(request, 'menu.html', {'items': items})

def book_table(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        date = request.POST.get('date')
        time = request.POST.get('time')
        guests = request.POST.get('guests')

        BookTable.objects.create(
            name=name,
            email=email,
            date=date,
            time=time,
            guests=guests
        )
        return redirect('home')

    return render(request, 'Book_Table.html')

def feedback(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Feedback.objects.create(
            name=name,
            email=email,
            message=message
        )
        return redirect('home')

    return render(request, 'feedback.html')