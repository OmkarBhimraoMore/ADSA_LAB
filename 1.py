class SkipList:
    def __init__(self):
        self.data = []

    # Insert operation
    def insert(self, value):
        if value not in self.data:
            self.data.append(value)
            self.data.sort()
            print(value, "inserted successfully")
        else:
            print("Value already exists")

    # Search operation
    def search(self, value):
        if value in self.data:
            print(value, "found")
        else:
            print("Value not found")

    # Delete operation
    def delete(self, value):
        if value in self.data:
            self.data.remove(value)
            print(value, "deleted successfully")
        else:
            print("Value not found")

    # Display operation
    def display(self):
        if len(self.data) == 0:
            print("List is empty")
        else:
            print("Skip List:", self.data)


# Main Program
s = SkipList()

while True:
    print("\n--- SKIP LIST OPERATIONS ---")
    print("1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        s.insert(value)

    elif choice == 2:
        value = int(input("Enter value to search: "))
        s.search(value)

    elif choice == 3:
        value = int(input("Enter value to delete: "))
        s.delete(value)

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Program ended")
        break

    else:
        print("Invalid choice")