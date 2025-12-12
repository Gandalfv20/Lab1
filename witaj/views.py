from django.http import HttpResponse
from django.shortcuts import render
from datetime import datetime

def hello(request, name):
    return HttpResponse(f"Witaj, {name}!")

def hello_template(request, name):
    return render(request, "witaj/hello.html", {"name": name})

def current_time(request):
    now = datetime.now()
    formatted_date = now.strftime("%d.%m.%Y")  # np. 22.09.2025
    formatted_time = now.strftime("%H:%M")     # np. 18:42
    context = {
        'date': formatted_date,
        'time': formatted_time
    }
    return render(request, 'time.html', context)