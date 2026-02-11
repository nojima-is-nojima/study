from django.shortcuts import render, redirect,get_object_or_404
from .models import Word
from .forms import WordForm

def list_words(request):
    words = Word.objects.all().order_by('-created_at')
    return render(request, 'wordbook/list_words.html',{'words':words})

def add_word(request):
    if request.method == "POST":
        form= WordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('wordbook:list_words')
    else:
        form = WordForm()
    return render(request,'wordbook/add_word.html',{'form':form})
