import time
import random


class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 20
        self.happiness = 80
        self.health = 100
        self.last_update = time.time()

    def update_status(self):
        current_time = time.time()
        elapsed = int(current_time - self.last_update)

        if elapsed >= 10:
            periods = elapsed // 10

            self.hunger = min(100, self.hunger + periods * 5)
            self.happiness = max(0, self.happiness - periods * 3)

            if self.hunger >= 80:
                self.health = max(0, self.health - periods * 5)

            if self.happiness <= 20:
                self.health = max(0, self.health - periods * 2)

            self.last_update += periods * 10

    def display_status(self):
        self.update_status()

        print("\n========== PET STATUS ==========")
        print(f"Pet Name : {self.name}")
        print(f"Hunger   : {self.hunger}/100")
        print(f"Happiness: {self.happiness}/100")
        print(f"Health   : {self.health}/100")
        print("================================")

    def feed(self):
        self.update_status()

        if self.health == 0:
            print(f"{self.name} is too weak to eat!")
            return

        self.hunger = max(0, self.hunger - 25)
        self.happiness = min(100, self.happiness + 5)

        print(f"\nYou fed {self.name}.")
        print("Your pet feels better!")

    def play(self):
        self.update_status()

        if self.health == 0:
            print(f"{self.name} is too weak to play!")
            return

        if self.hunger >= 80:
            print(f"{self.name} is too hungry to play!")
            return

        self.happiness = min(100, self.happiness + 20)
        self.hunger = min(100, self.hunger + 10)

        print(f"\nYou played with {self.name}.")
        print("Your pet is very happy!")

    def visit_vet(self):
        self.update_status()

        self.health = min(100, self.health + 30)

        print(f"\n{self.name} visited the vet.")
        print("Health has improved!")

    def show_message(self):
        self.update_status()

        if self.health == 0:
            print(f"{self.name} needs immediate veterinary care!")
        elif self.hunger >= 70:
            print(f"{self.name} is hungry. Please feed your pet!")
        elif self.happiness <= 30:
            print(f"{self.name} is sad. Spend some time playing!")
        elif self.health <= 40:
            print(f"{self.name} is not feeling well. Visit the vet!")
        else:
            print(f"{self.name} is feeling great!")


def main():
    print("===================================")
    print("       PET HORIZONS GAME")
    print("       Virtual Pet Simulator")
    print("===================================")

    pet_name = input("\nEnter your pet's name: ").strip()

    while not pet_name:
        print("Pet name cannot be empty.")
        pet_name = input("Enter your pet's name: ").strip()

    pet = Pet(pet_name)

    print(f"\nWelcome! {pet.name} is your new virtual pet.")

    while True:
        pet.update_status()

        print("\n========== MAIN MENU ==========")
        print("1. Check Pet Status")
        print("2. Feed Pet")
        print("3. Play with Pet")
        print("4. Visit Vet")
        print("5. Pet's Mood")
        print("6. Exit Game")
        print("===============================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            pet.display_status()

        elif choice == "2":
            pet.feed()

        elif choice == "3":
            pet.play()

        elif choice == "4":
            pet.visit_vet()

        elif choice == "5":
            pet.show_message()

        elif choice == "6":
            print(f"\nGoodbye! Take care of {pet.name}!")
            print("Remember: Responsibility makes pets happy!")
            break

        else:
            print("\nInvalid choice! Please select 1-6.")

        time.sleep(1)


if __name__ == "__main__":
    main()
