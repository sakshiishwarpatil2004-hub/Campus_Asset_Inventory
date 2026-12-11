from models.asset import AssetStateError, ValidationError
from services.asset_service import AssetService
from storage.json_storage import JsonStorage, StorageError

def menu() -> None:
    service = AssetService(JsonStorage("assets.json"))
    service.storage.ensure_file()
    while True:
        print("\n1.Create 2.List 3.Search 4.Update 5.Delete 6.Issue 7.Return 0.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            if choice == "1":
                a = service.create_asset(input("ID: "), input("Name: "), input("Category: "), input("Purchase Date (YYYY-MM-DD): "), input("Condition [good]: ") or "good")
                print("Created:", a)
            elif choice == "2":
                for item in service.list_assets():
                    print(item)
            elif choice == "3":
                for item in service.search_assets(input("Query: ")):
                    print(item)
            elif choice == "4":
                aid = input("ID: ")
                a = service.update_asset(aid, input("Name (blank=skip): ") or None, input("Category (blank=skip): ") or None, input("Condition (blank=skip): ") or None, input("Status (blank=skip): ") or None)
                print("Updated:", a)
            elif choice == "5":
                service.delete_asset(input("ID: "))
                print("Deleted.")
            elif choice == "6":
                a = service.issue_asset(input("ID: "), input("Borrower: "), input("Issue Date (YYYY-MM-DD): "), input("Expected Return (YYYY-MM-DD): "))
                print("Issued:", a)
            elif choice == "7":
                a = service.return_asset(input("ID: "), input("Returned Date (YYYY-MM-DD): "))
                print("Returned:", a)
            else:
                print("Invalid choice.")
        except (ValidationError, AssetStateError, KeyError, StorageError) as exc:
            print("Error:", exc)

if __name__ == "__main__":
    menu()
