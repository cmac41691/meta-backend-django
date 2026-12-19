
# 2026-12-03 2026-12-03 Application-level urls.py
# Python implementation WIP v1.6
from django.urls import path
from . import views


urlpatterns = [
    path('home/', views.home, name='index.html'),
    path('about/', views.about, name='about.html'),
    path('book/', views.book, name='book.html'),
    path('menu/', views.menu, name='menu.html')
]
