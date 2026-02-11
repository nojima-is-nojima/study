from django.shortcuts import render, redirect, get_object_or_404
from .models import JournalEntry
from .forms import JournalEntryForm


def list_entries(request):
    entries = JournalEntry.objects.order_by("-date")
    return render(request, "journal/list_entries.html", {"entries": entries})


def add_entry(request):
    if request.method == "POST":
        form = JournalEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("journal:list_entries")
    else:
        form = JournalEntryForm()
    return render(request, "journal/add_entry.html", {"form": form})


def edit_entry(request, pk):
    entry = get_object_or_404(JournalEntry, pk=pk)
    if request.method == "POST":
        form = JournalEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect("journal:list_entries")
    else:
        form = JournalEntryForm(instance=entry)
    return render(request, "journal/add_entry.html", {"form": form, "mode": "edit"})


def delete_entry(request, pk):
    entry = get_object_or_404(JournalEntry, pk=pk)
    if request.method == "POST":
        entry.delete()
        return redirect("journal:list_entries")
    return render(request, "journal/confirm_delete.html", {"entry": entry})


# Create your views here.
