from fastapi import APIRouter, HTTPException
from app.models import Item

router = APIRouter()

# ✅ Root endpoint
@router.get("/")
async def root():
    return {"message": "Welcome to FastAPI + Tortoise + MySQL"}

# ✅ Create Item
@router.post("/items/")
async def create_item(name: str, price: float):
    item = await Item.create(name=name, price=price)
    return item

# ✅ Get all Items
@router.get("/items/")
async def get_items():
    items = await Item.all()
    return items

# ✅ Get single Item by ID
@router.get("/items/{item_id}")
async def get_item(item_id: int):
    item = await Item.get_or_none(id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# ✅ Update Item by ID (PUT replaces entire object)
@router.put("/items/{item_id}")
async def update_item(item_id: int, name: str, price: float):
    item = await Item.get_or_none(id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item.name = name
    item.price = price
    await item.save()
    return item

# ✅ Patch Item by ID (PATCH updates partial fields)
@router.patch("/items/{item_id}")
async def patch_item(item_id: int, name: str | None = None, price: float | None = None):
    item = await Item.get_or_none(id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if name is not None:
        item.name = name
    if price is not None:
        item.price = price
    await item.save()
    return item

# ✅ Delete Item by ID
@router.delete("/items/{item_id}")
async def delete_item(item_id: int):
    item = await Item.get_or_none(id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    await item.delete()
    return {"message": f"Item {item_id} deleted successfully"}

# POST → Create a new record.
#
# GET → Retrieve records (all or single by ID).
#
# PUT → Replace an entire record (all fields required).
#
# PATCH → Update partial fields (optional).
#
# DELETE → Delete a record by ID.