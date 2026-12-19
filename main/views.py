
from django.shortcuts import render

def home(request):
    return render(request, 'main/home.html')


def melodies(request):
    return render(request, 'main/melodies.html')



