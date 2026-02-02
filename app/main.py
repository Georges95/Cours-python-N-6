def show_contacts(contacts: list[dict]) -> None:
    print()
    print("=== Contacts ===")

    if len(contacts) == 0:
        print("Aucun contact.")
        return

    for i in range(len(contacts)):
        contact = contacts[i]
        print(f"{i} - {contact['name']} ({contact['phone']})")


def add_contact(contacts: list[dict]) -> None:
    print()
    name = input("Nom du contact : ")
    phone = input("Téléphone : ")

    if name == "" or phone == "":
        print("Nom ou téléphone vide, ajout annulé.")
        return

    contact = {
        "name": name,
        "phone": phone
    }

    contacts.append(contact)
    print("Contact ajouté ✅")


def remove_contact(contacts: list[dict]) -> None:
    print()
    if len(contacts) == 0:
        print("Aucun contact à supprimer.")
        return

    index_text = input("Index à supprimer : ")

    if not index_text.isdigit():
        print("Erreur : tu dois entrer un numéro.")
        return

    index = int(index_text)

    if index < 0 or index >= len(contacts):
        print("Erreur : index hors limite.")
        return

    removed = contacts.pop(index)
    print(f"Contact supprimé : {removed['name']} ({removed['phone']})")


def main() -> None:
    contacts: list[dict] = []

    while True:
        print()
        print("=== MENU CONTACTS ===")
        print("1 - Voir les contacts")
        print("2 - Ajouter un contact")
        print("3 - Supprimer un contact")
        print("4 - Quitter")

        choice = input("Choix : ")

        if choice == "1":
            show_contacts(contacts)

        elif choice == "2":
            add_contact(contacts)

        elif choice == "3":
            remove_contact(contacts)

        elif choice == "4":
            print("Au revoir")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
