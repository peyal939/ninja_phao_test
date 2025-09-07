from django.shortcuts import render, redirect, get_object_or_404
from .models import Item, IoTData


def home(request):
    items = Item.objects.all()
    return render(request, "frontend/home.html", {"items": items})


def item_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        Item.objects.create(name=name, description=description)
        return redirect("home")
    return render(request, "frontend/item_form.html")


def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.description = request.POST.get("description")
        item.save()
        return redirect("home")
    return render(request, "frontend/item_form.html", {"item": item})


def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        item.delete()
        return redirect("home")
    return render(request, "frontend/item_confirm_delete.html", {"item": item})


def iot_data(request):
    return render(request, "frontend/iot_data.html")
