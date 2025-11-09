# ---------------------------------------
# Railway Reservation System
# Using Binary Search Tree (BST) + Queue + Dictionary
# ---------------------------------------

from collections import deque

# -------------------- BST Node --------------------
class PassengerNode:
    def __init__(self, name, age, seat_no):
        self.name = name
        self.age = age
        self.seat_no = seat_no
        self.left = None
        self.right = None

# -------------------- BST Class --------------------
class PassengerBST:
    def __init__(self):
        self.root = None

    def insert(self, name, age, seat_no):
        new_node = PassengerNode(name, age, seat_no)
        if not self.root:
            self.root = new_node
        else:
            self._insert(self.root, new_node)

    def _insert(self, root, node):
        if node.name.lower() < root.name.lower():
            if root.left:
                self._insert(root.left, node)
            else:
                root.left = node
        else:
            if root.right:
                self._insert(root.right, node)
            else:
                root.right = node

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(f"Name: {root.name}, Age: {root.age}, Seat No: {root.seat_no}")
            self.inorder(root.right)

    def search(self, root, name):
        if not root:
            return None
        if root.name.lower() == name.lower():
            return root
        elif name.lower() < root.name.lower():
            return self.search(root.left, name)
        else:
            return self.search(root.right, name)

    def delete(self, root, name):
        if not root:
            return root

        if name.lower() < root.name.lower():
            root.left = self.delete(root.left, name)
        elif name.lower() > root.name.lower():
            root.right = self.delete(root.right, name)
        else:
            # Node with one or no child
            if not root.left:
                return root.right
            elif not root.right:
                return root.left

            # Node with two children
            min_larger_node = self._find_min(root.right)
            root.name, root.age, root.seat_no = (
                min_larger_node.name,
                min_larger_node.age,
                min_larger_node.seat_no,
            )
            root.right = self.delete(root.right, min_larger_node.name)
        return root

    def _find_min(self, node):
        current = node
        while current.left:
            current = current.left
        return current


# -------------------- Global Variables --------------------
TOTAL_SEATS = 5
available_seats = list(range(1, TOTAL_SEATS + 1))
waiting_list = deque()
passenger_tree = PassengerBST()
passenger_map = {}  # name -> details dictionary


# -------------------- Functions --------------------

def book_ticket():
    global available_seats

    name = input("Enter passenger name: ")
    age = input("Enter age: ")

    if name in passenger_map:
        print("\n❌ Passenger already booked!\n")
        return

    if available_seats:
        seat_no = available_seats.pop(0)
        passenger_tree.insert(name, age, seat_no)
        passenger_map[name] = {"age": age, "seat": seat_no, "status": "Confirmed"}
        print(f"\n✅ Ticket booked successfully for {name} (Seat {seat_no})\n")
    else:
        waiting_list.append((name, age))
        passenger_map[name] = {"age": age, "seat": None, "status": "Waiting"}
        print(f"\n⚠️ No seats available! {name} added to waiting list (Position {len(waiting_list)})\n")


def cancel_ticket():
    global available_seats
    name = input("Enter passenger name to cancel: ")

    if name not in passenger_map:
        print("\n❌ Passenger not found!\n")
        return

    details = passenger_map[name]

    if details["status"] == "Confirmed":
        seat_no = details["seat"]
        available_seats.append(seat_no)
        available_seats.sort()
        passenger_tree.root = passenger_tree.delete(passenger_tree.root, name)
        del passenger_map[name]
        print(f"\n🗑️ Ticket cancelled for {name} (Seat {seat_no})")

        # Assign seat to waiting passenger if exists
        if waiting_list:
            next_passenger = waiting_list.popleft()
            passenger_tree.insert(next_passenger[0], next_passenger[1], seat_no)
            passenger_map[next_passenger[0]] = {
                "age": next_passenger[1],
                "seat": seat_no,
                "status": "Confirmed",
            }
            print(f"🎟️ Seat reassigned to {next_passenger[0]} from waiting list.\n")
    else:
        waiting_list.remove((name, details["age"]))
        del passenger_map[name]
        print(f"\n🗑️ {name} removed from waiting list.\n")


def search_passenger():
    name = input("Enter passenger name to search: ")
    result = passenger_tree.search(passenger_tree.root, name)
    if result:
        print(f"\nFound Passenger:\nName: {result.name}\nAge: {result.age}\nSeat No: {result.seat_no}\n")
    elif name in passenger_map and passenger_map[name]["status"] == "Waiting":
        print(f"\n{ name } is in the waiting list.\n")
    else:
        print("\n❌ Passenger not found!\n")


def display_all():
    if not passenger_tree.root and not waiting_list:
        print("\nNo passengers found.\n")
        return

    print("\n🚆 Confirmed Passengers :")
    passenger_tree.inorder(passenger_tree.root)

    if waiting_list:
        print("\n🕒 Waiting List:")
        for i, p in enumerate(waiting_list, start=1):
            print(f"{i}. Name: {p[0]}, Age: {p[1]}")
    print()


def display_seats():
    print("\nSeat Status:")
    for i in range(1, TOTAL_SEATS + 1):
        if any(p["seat"] == i for p in passenger_map.values() if p["status"] == "Confirmed"):
            print(f"Seat {i}: Booked")
        else:
            print(f"Seat {i}: Available")
    print()


# -------------------- Main Menu --------------------

def main():
    while True:
        print("========== RAILWAY RESERVATION SYSTEM ==========")
        print("1. Book Ticket")
        print("2. Cancel Ticket")
        print("3. Search Passenger")
        print("4. Display All Passengers")
        print("5. Display Seat Status")
        print("6. Exit")
        print("===============================================")

        choice = input("Enter your choice: ")

        if choice == '1':
            book_ticket()
        elif choice == '2':
            cancel_ticket()
        elif choice == '3':
            search_passenger()
        elif choice == '4':
            display_all()
        elif choice == '5':
            display_seats()
        elif choice == '6':
            print("\n👋 Thank you for using the Railway Reservation System!\n")
            break
        else:
            print("\n❌ Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
