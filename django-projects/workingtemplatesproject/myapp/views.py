from django.shortcuts import render

# Create your views here.

#function Home(request):
#RETURN render(request, index.html)
def home(request):
    return render(request,'index.html')
#function About(request):
#Return render(request, about.html)
def about(request):
    return render(request,'about.html')
#function Book(request):
#Return render(request, book.html)
def book(request):
    return render(request, 'book.html')
#function Menu(request):
def menu(request):
    return render(request, 'menu.html')
#Return render(request, menu.html)


