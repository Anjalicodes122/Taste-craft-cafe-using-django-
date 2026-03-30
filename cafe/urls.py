from django.urls import path
from cafe import views
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('menu/', views.menu, name='menu'),
    path('book/', views.BookTable, name='BookTable'),
    path('feedback/', views.feedback, name='feedback'),
]