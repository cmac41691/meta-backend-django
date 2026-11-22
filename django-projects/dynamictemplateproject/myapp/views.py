from django.shortcuts import render

# Create your views here.
from .models import Menu
def menu(request):
    # Retrieve all menu records from the Menu model

    new_menu = Menu.objects.all()

    context = {
        'menu': new_menu
    }

    return render(
        request,
        'menu.html',
        context
    )
