#2. menu_management.py

def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu


def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in menu.")
    return menu


def check_item(menu, item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"


if __name__ == "__main__":
    initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]

    initial_menu = add_item(initial_menu, "Tacos")
    initial_menu = remove_item(initial_menu, "Salad")

    print("Updated menu:", initial_menu)
    print("Availability:", check_item(initial_menu, "Pizza"))
