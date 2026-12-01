
"""Menu-driven contact book persisted to a JSON file between runs."""

import json
from pathlib import Path

CONTACTS_FILE = Path("contacts.json")


def load_contacts(filepath: Path = CONTACTS_FILE) -> list[dict]:
    """Load contacts from JSON, starting empty if the file is missing or broken."""
    if not filepath.exists():
        return []
    try:
        data = json.loads(filepath.read_text(encoding="utf-8"))
        if isinstance(data, list) and all(isinstance(item, dict) for item in data):
            return data
    except (json.JSONDecodeError, OSError):
        pass
    print("Warning: contacts file was missing or unreadable. Starting with an empty contact book.")
    return []


def save_contacts(contacts: list[dict], filepath: Path = CONTACTS_FILE) -> None:
    """Save the contacts list to JSON."""
    filepath.write_text(json.dumps(contacts, indent=2), encoding="utf-8")


def prompt_non_empty(prompt: str) -> str:
    """Prompt the user until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def display_contacts(contacts: list[dict]) -> None:
    """Print a numbered list of contacts."""
    if not contacts:
        print("\nNo contacts found.")
        return

    print("\n--- Contacts ---")
    for idx, contact in enumerate(contacts, start=1):
        name = contact.get("name", "")
        phone = contact.get("phone", "")
        email = contact.get("email", "")
        email_part = f" | {email}" if email else ""
        print(f"{idx}. {name} — {phone}{email_part}")


def select_contact_index(contacts: list[dict], action: str) -> int | None:
    """Display contacts and ask the user to pick one by number."""
    display_contacts(contacts)
    if not contacts:
        return None

    raw = input(f"\nEnter the contact number to {action} (or press Enter to cancel): ").strip()
    if not raw:
        return None

    try:
        choice = int(raw)
        if 1 <= choice <= len(contacts):
            return choice - 1
    except ValueError:
        pass

    print("Invalid selection.")
    return None


def add_contact(contacts: list[dict]) -> None:
    """Add a new contact and save."""
    print("\n--- Add Contact ---")
    name = prompt_non_empty("Name: ")
    phone = prompt_non_empty("Phone: ")
    email = input("Email (optional): ").strip()

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print(f"Saved contact '{name}'.")


def search_contacts(contacts: list[dict]) -> None:
    """Search contacts by partial, case-insensitive name match."""
    query = input("\nSearch name (partial match): ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return

    matches = [c for c in contacts if query in c.get("name", "").lower()]
    if not matches:
        print(f"No contacts matching '{query}'.")
        return

    display_contacts(matches)


def edit_contact(contacts: list[dict]) -> None:
    """Edit an existing contact's fields (press Enter to keep current value)."""
    index = select_contact_index(contacts, "edit")
    if index is None:
        return

    current = contacts[index]
    print(f"\nEditing '{current['name']}' (press Enter to keep current value):")

    new_name = input(f"Name [{current['name']}]: ").strip()
    new_phone = input(f"Phone [{current['phone']}]: ").strip()
    new_email = input(f"Email [{current.get('email', '')}]: ").strip()

    if new_name:
        current["name"] = new_name
    if new_phone:
        current["phone"] = new_phone
    if new_email:
        current["email"] = new_email

    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts: list[dict]) -> None:
    """Delete a contact by number and save."""
    index = select_contact_index(contacts, "delete")
    if index is None:
        return

    removed = contacts.pop(index)
    save_contacts(contacts)
    print(f"Deleted contact '{removed['name']}'.")


def main() -> None:
    """Run the menu loop."""
    contacts = load_contacts()

    while True:
        print("\n=== Contact Book ===")
        print("1. List contacts")
        print("2. Add contact")
        print("3. Search contacts")
        print("4. Edit contact")
        print("5. Delete contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            display_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
