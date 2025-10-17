from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def addbook(request):
    return render(request,'addbook.html')


def viewbook(request):
    return render(request, 'viewbook.html')

