from content_based import recommend
from collaborative import recommend_popular

print("🎵 MUSIC RECOMMENDATION SYSTEM 🎵")

while True:
    print("\n1. Recommend similar songs (Content-Based)")
    print("2. Show popular songs")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        song = input("Enter song name exactly as in dataset: ")
        recommend(song)

    elif choice == "2":
        recommend_popular()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
