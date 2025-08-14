import json
import os

FILENAME = "notes.json"

# Load notes from file
def load_notes():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# Save notes to file
def save_notes(notes):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=4)

# Add a new note
def add_note():
    title = input("Enter note title: ").strip()
    content = input("Enter note content: ").strip()
    notes = load_notes()
    notes.append({"title": title, "content": content})
    save_notes(notes)
    print("✅ Note added successfully!")

# List all notes
def list_notes():
    notes = load_notes()
    if not notes:
        print("📭 No notes found.")
        return
    print("\n📒 Your Notes:")
    for idx, note in enumerate(notes, 1):
        print(f"{idx}. {note['title']}")

# Search notes by title
def search_notes():
    keyword = input("Enter search keyword: ").strip().lower()
    notes = load_notes()
    results = [n for n in notes if keyword in n['title'].lower()]
    if not results:
        print("🔍 No matching notes found.")
    else:
        print("\n🔍 Search Results:")
        for note in results:
            print(f"Title: {note['title']}\nContent: {note['content']}\n")

# Delete a note
def delete_note():
    list_notes()
    notes = load_notes()
    try:
        choice = int(input("Enter note number to delete: "))
        if 1 <= choice <= len(notes):
            deleted = notes.pop(choice - 1)
            save_notes(notes)
            print(f"🗑️ Deleted note: {deleted['title']}")
        else:
            print("❌ Invalid note number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Main CLI Menu
def main():
    while True:
        print("\n===== Notes Manager =====")
        print("1. Add Note")
        print("2. List Notes")
        print("3. Search Notes")
        print("4. Delete Note")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_note()
        elif choice == "2":
            list_notes()
        elif choice == "3":
            search_notes()
        elif choice == "4":
            delete_note()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
