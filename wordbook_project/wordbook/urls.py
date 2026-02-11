from django.urls import path
from . import views

app_name= 'wordbook'

urlpatterns =[
    path('',views.list_words,name='list_words'),
    path('add/',views.add_word,name='add_word'),
]