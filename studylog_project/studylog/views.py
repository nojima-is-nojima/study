from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudyRecordForm
from .models import StudyRecord
from django.db.models import Sum, Avg
from django.utils import timezone
from datetime import timedelta


def add_record(request):
    if request.method == "POST":
        form = StudyRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("studylog:list_records")
    else:
        form = StudyRecordForm()
    return render(request, "studylog/add_record.html", {"form": form, "mode": "add"})


def list_records(request):
    records = StudyRecord.objects.order_by("-date")
    total_hours = sum(r.hours for r in records)

    today = timezone.now().date()

    week_start = today - timedelta(days=today.weekday())
    week_records = records.filter(date__gte=week_start)
    week_total = week_records.aggregate(Sum("hours"))["hours__sum"] or 0

    month_start = today.replace(day=1)
    month_records = records.filter(date__gte=month_start)
    month_total = month_records.aggregate(Sum("hours"))["hours__sum"] or 0

    average_hours = records.aggregate(Avg("hours"))["hours__avg"] or 0
    return render(
        request,
        "studylog/list_records.html",
        {
            "records": records,
            "total_hours": total_hours,
            "week_total": week_total,
            "month_total": month_total,
            "average_hours": round(average_hours, 2),
        },
    )


def edit_record(request, pk):
    record = get_object_or_404(StudyRecord, pk=pk)
    if request.method == "POST":
        form = StudyRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("studylog:list_records")
    else:
        form = StudyRecordForm(instance=record)
    return render(request, "studylog/add_record.html", {"form": form, "mode": "edit"})


def delete_record(request, pk):
    record = get_object_or_404(StudyRecord, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("studylog:list_records")
    return render(request, "studylog/confirm_delete.html", {"record": record})
