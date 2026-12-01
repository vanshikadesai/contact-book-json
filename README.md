# Contact Book (JSON)

A menu-driven Python contact book that persists contacts in `contacts.json` across runs. Supports adding, listing, partial-name searching, editing, and deleting contacts, and starts cleanly with an empty list if `contacts.json` is missing or corrupted.

## Requirements

- Python 3.10 or higher (standard library only; no external packages required)

## How to Run

1. Open a terminal in the project folder.
2. Run:

```bash
python contact_book.py
```

3. Choose an option (`1`–`6`) from the menu. Changes are written to `contacts.json` immediately so they remain available when you restart the script.

## Decisions Made

- **Graceful fallback on missing/broken JSON:** `load_contacts()` catches `json.JSONDecodeError` and `OSError` and validates that the top-level JSON structure is a list of dictionaries, starting empty instead of crashing.
- **Immediate persistence:** Every add, edit, and delete writes straight to `contacts.json` so unsaved changes are never lost if the terminal closes unexpectedly.
- **Partial, case-insensitive search:** Uses substring matching (`query.lower() in name.lower()`) so typing `"ann"` matches `"Ananya"` and `"Joanna"`.
- **Keep-current editing:** Pressing Enter while editing leaves the existing field untouched.
