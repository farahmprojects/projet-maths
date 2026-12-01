from lancement import lancer

def main():
    while True:
        choix = input("\nEnsemble à étudier (A à G, Q pour quitter) : ").strip().upper()
        if choix == "Q":
            break
        lancer(choix)

if __name__ == "__main__":
    main()
