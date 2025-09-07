from django.contrib import admin
from django.urls import path, include

from ninja import NinjaAPI
from frontend.models import Item, IoTData
from ninja import Schema
from datetime import datetime

api = NinjaAPI()


class ItemSchema(Schema):
    id: int = None
    name: str
    description: str = ""


class IoTDataSchema(Schema):
    id: int = None
    device_id: str
    value: float
    timestamp: datetime


@api.get("/add")
def add(request, a: int, b: int):
    return {"result": a + b}


@api.get("/iotdata", response=list[IoTDataSchema])
def list_iotdata(request):
    return list(IoTData.objects.all())


# CRUD endpoints
@api.get("/items", response=list[ItemSchema])
def list_items(request):
    return list(Item.objects.all())


@api.post("/items", response=ItemSchema)
def create_item(request, data: ItemSchema):
    item = Item.objects.create(name=data.name, description=data.description)
    return item


@api.put("/items/{item_id}", response=ItemSchema)
def update_item(request, item_id: int, data: ItemSchema):
    item = Item.objects.get(id=item_id)
    item.name = data.name
    item.description = data.description
    item.save()
    return item


@api.delete("/items/{item_id}")
def delete_item(request, item_id: int):
    item = Item.objects.get(id=item_id)
    item.delete()
    return {"success": True}


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
    path("", include("frontend.urls")),
]
