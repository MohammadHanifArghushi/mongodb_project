from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["shopping_app_db"]

stores_collection = db.stores
lists_collection = db.shopping_lists

def get_object_id_input(prompt):
    id_string = input(prompt).strip()
    try:
        return ObjectId(id_string)
    except Exception:
        print("Error: Invalid ID format")
        return None

def find_store_by_id(store_id):
    return stores_collection.find_one({"_id": store_id})

def list_all_stores():
    print("\n- All Stores -")
    for store in stores_collection.find():
        print(f"ID: {store['_id']} | Name: {store.get('name', 'N/A')} | Address: {store.get('location_address', 'N/A')}")

def list_all_lists():
    print("\n- All Shopping Lists -")
    for s_list in lists_collection.find():
        item_count = len(s_list.get('items', []))
        is_done = "DONE" if s_list.get('is_completed', False) else "PENDING"
        print(f"ID: {s_list['_id']} | Name: {s_list.get('list_name', 'N/A')} | Store ID: {s_list.get('store_id', 'N/A')} | Items: {item_count} | Status: {is_done}")

def create_store():
    print("\nCreate new store")
    name = input("Enter store name: ").strip()
    address = input("Enter store address: ").strip()
    new_store = {
        "name": name,
        "location_address": address,
        "hours_open": input("Enter open hours: ")
    }
    result = stores_collection.insert_one(new_store)
    print(f"Store created with ID: {result.inserted_id}")

def create_list():
    print("\nCreate new shopping list")
    list_all_stores()
    store_id_input = get_object_id_input("Enter the ID of the store: ")
    if not store_id_input or not find_store_by_id(store_id_input):
        print("ERROR: store id is invalid")
        return
    list_name = input("Enter list name: ").strip()
    shopper_name = input("Enter shopper name: ").strip()
    new_list = {
        "store_id": store_id_input,
        "list_name": list_name,
        "shopper_name": shopper_name,
        "is_completed": False,
        "items": [
            {"item_name": "Milk", "quantity": 1, "is_purchased": False},
            {"item_name": "Bread", "quantity": 1, "is_purchased": False}
        ]
    }
    result = lists_collection.insert_one(new_list)
    print(f"List created with ID: {result.inserted_id}")

def update_store_name():
    list_all_stores()
    store_id = get_object_id_input("Enter ID of store to update: ")
    if not store_id or not find_store_by_id(store_id):
        print("Store not found")
        return
    new_name = input(f"Enter new name: ").strip()
    result = stores_collection.update_one({"_id": store_id}, {"$set": {"name": new_name}})
    print(f"Updated {result.modified_count} store")

def update_list_status():
    list_all_lists()
    list_id = get_object_id_input("Enter ID of shopping list: ")
    if not list_id or not lists_collection.find_one({"_id": list_id}):
        print("List not found")
        return
    status_input = input("Mark as completed? (Y/N): ").upper()
    new_status = status_input == 'Y'
    result = lists_collection.update_one({"_id": list_id}, {"$set": {"is_completed": new_status}})
    print(f"Updated list status to {new_status}")

def delete_store():
    list_all_stores()
    store_id = get_object_id_input("Enter ID of store to delete: ")
    if lists_collection.find_one({"store_id": store_id}):
        print("ERROR: Cannot delete, store is referenced by shopping lists")
        return
    result = stores_collection.delete_one({"_id": store_id})
    if result.deleted_count:
        print(f"Deleted {result.deleted_count} store")
    else:
        print("Store not found")

def delete_list():
    list_all_lists()
    list_id = get_object_id_input("Enter ID of shopping list to delete: ")
    result = lists_collection.delete_one({"_id": list_id})
    if result.deleted_count:
        print(f"Deleted {result.deleted_count} list")
    else:
        print("List not found")
def display_menu():
    print("\n" + "-"*30)
    print("  SHOPPING APP MENU")
    print("-"*30)
    print("STORES:")
    print(" 1. List all stores")
    print(" 2. Create store")
    print(" 3. Update store name")
    print(" 4. Delete store")
    print("\nSHOPPING LISTS:")
    print(" 5. List all lists")
    print(" 6. Create list")
    print(" 7. Update list status")
    print(" 8. Delete list")
    print("\n 9. Exit")
    return input("Choose option: ")

def main():
    while True:
        choice = display_menu()
        if choice == '1':
            list_all_stores()
        elif choice == '2':
            create_store()
        elif choice == '3':
            update_store_name()
        elif choice == '4':
            delete_store()
        elif choice == '5':
            list_all_lists()
        elif choice == '6':
            create_list()
        elif choice == '7':
            update_list_status()
        elif choice == '8':
            delete_list()
        elif choice == '9':
            print("Goodbye!")
            break
        else:
            print("Invalid choice :(")

if __name__ == "__main__":
    main()