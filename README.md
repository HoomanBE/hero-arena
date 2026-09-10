# Hero Arena 🏆

A simple text-based RPG battle game built with Python and Object-Oriented Programming (OOP).

Hero Arena is a learning project that evolves through multiple versions, with each version introducing new programming concepts, mechanics, and improvements.

---

## 🎮 Current Version

**V5.0**

---

## 📌 Features

### V1

* Choose your hero name
* Choose between 3 hero classes:

  * Bandit
  * Samurai
  * Knight
* Each class has different HP and Damage
* Random enemy class selection
* Turn-based combat
* Hero and enemy status display
* Win/Lose conditions

### V2 — OOP Refactor

V2 focuses mainly on improving the code structure and applying better Object-Oriented Programming concepts.

#### Improvements over V1:

* Added a base `Character` class
* `Hero` and `Enemy` now inherit from `Character`
* Removed duplicated code between `Hero` and `Enemy`
* Centralized class statistics using a dictionary
* Separated class selection from character setup
* Added `try/except` input validation
* Improved enemy name selection using a dictionary
* Made `attack()` reusable with a generic `target`
* Made `show_status()` reusable for both Hero and Enemy
* Improved code organization and maintainability

### V3 — Item & Combat System

V3 introduces a more advanced item and combat system, making the game more modular and expandable.

#### Improvements over V2:

* Added a **Weapon system** with different weapons and damage values
* Added a **Potion system** that can restore HP and increase weapon damage
* Added an **Inventory system** for managing items
* Added the ability to **use potions** from the inventory
* Added **weapon selection** for the Hero
* Added **random weapon and potion generation** for enemies
* Added an **item looting system** when an enemy is defeated
* Changed the combat system so character damage is determined by their **equipped weapon**
* Added an `is_dead()` method to handle death and game-ending conditions
* Improved OOP design by separating responsibilities into `Character`, `Weapon`, `Potion`, and `Inventory` classes
* Used **composition** by giving each character their own inventory
* Improved code reusability and maintainability
* Made the game structure more **modular and scalable**, allowing new weapons, potions, and items to be added more easily

#### V2 → V3

**V2:**

Characters had fixed damage values and a basic combat system.

**V3:**

Characters can now equip weapons, use potions, manage inventories, and loot items from defeated enemies, creating a more complete and flexible combat system.

### V4 — Interactive Turn-Based Combat & Enemy AI

V4 introduces a more interactive and dynamic turn-based combat system.

#### Improvements over V3:

* Added a **turn-based combat system**
* Added a player action menu with three options:

  * Attack
  * Use Potion
  * Show Status
* Added basic **Enemy AI**, allowing the enemy to randomly choose between attacking and using a potion
* Moved potion usage logic into the shared `Character` class through the new `use_potion()` method
* Improved **code reusability** by allowing both Hero and Enemy to use potions using the same method
* Added separate `show_status()` methods for Hero and Enemy to provide clearer output
* Added **input validation** for combat actions
* Added the ability to check the Hero's status during combat
* Improved the overall **game loop and combat flow**
* Made combat more interactive by requiring the player to make a decision every turn
* Improved the separation of responsibilities between `Character`, `Hero`, `Enemy`, `Inventory`, `Weapon`, and `Potion`
* Made the game structure more modular and easier to expand with future combat mechanics and enemy behaviors

#### V3 → V4

**V3:**

The game had weapons, potions, inventories, and looting, but combat followed a mostly fixed sequence.

**V4:**

The game now uses a **turn-based combat system** where the player chooses an action each turn, while the enemy has basic AI to decide whether to attack or use a potion.

### V5 — Item Abstraction & Factory Pattern

V5 introduces a more advanced object-oriented design with item abstraction, polymorphism, and the Factory Pattern.

#### Improvements over V4:

* Added a base **`Item`** class for common item properties
* Made `Weapon` and `Potion` inherit from the `Item` class
* Introduced the **Factory Pattern** with `WeaponFactory` and `PotionFactory`
* Separated individual weapons into their own classes:

  * `Sword`
  * `Spear`
  * `Bow`
* Separated individual potions into their own classes:

  * `Swallow`
  * `Shrike`
  * `Blizzard`
* Added **polymorphic weapon behavior** through the `attack_effect()` method
* Each weapon now has its own attack effect without changing the main `Character.attack()` method
* Moved potion effects into the `Potion.use()` method, improving separation of responsibilities
* Improved **encapsulation and class responsibilities**
* Reduced direct dependencies between `HeroArena` and concrete weapon/potion classes
* Improved code reusability and maintainability
* Made the project easier to extend with new weapons, potions, and item types

#### V4 → V5

**V4:**

The game had weapons and potions, but their creation and behavior were more directly handled by the game and character classes.

**V5:**

The project now uses **Inheritance, Polymorphism, Composition, and the Factory Pattern** to create a more modular and scalable object-oriented architecture.

---

## 🧠 OOP Concepts Used

* Classes and Objects
* Inheritance
* Composition
* Polymorphism
* Encapsulation
* Code Reusability
* Dictionaries
* Exception Handling
* Methods
* Object Interaction
* Separation of Responsibilities
* Factory Pattern
* Basic AI / Random Decision Making

---

## ⚔️ Character Classes

| Class   | HP | Damage |
| ------- | -: | -----: |
| Bandit  | 50 |     50 |
| Samurai | 30 |     70 |
| Knight  | 80 |     20 |

> In V3, V4, and V5, character damage is primarily determined by the equipped weapon rather than only by the character class.

---

## 📂 Project Structure

```text
Hero Arena/
│
├── V1/
│   └── hero_arena_v1.py
│
├── V2/
│   └── hero_arena_v2.py
│
├── V3/
│   └── hero_arena_v3.py
│
├── V4/
│   └── hero_arena_v4.py
│
├── V5/
│   └── hero_arena_v5.py
│
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

Make sure Python is installed, then run the latest version:

```bash
python V5/hero_arena_v5.py
```

---

## 🚀 Version History

### V1.0

The first playable version of Hero Arena, featuring basic hero creation, enemy generation, and turn-based combat.

### V2.0

A major OOP refactor focused on inheritance, code reuse, cleaner class design, input validation, and better maintainability.

### V3.0

Introduced a complete item and inventory system with weapons, potions, looting, weapon-based damage, and a more modular combat system.

### V4.0

Introduced interactive turn-based combat, player action selection, basic enemy AI, reusable potion usage, improved input validation, and a more dynamic game loop.

### V5.0

Introduced item abstraction, polymorphism, individual weapon and potion classes, and the Factory Pattern for a more modular and scalable OOP architecture.

---

## 🔮 Future Versions

Future versions will introduce more gameplay mechanics and continue improving the project's architecture, such as:

* More weapons
* More potions and item types
* More advanced combat mechanics
* More character classes
* Better enemy AI
* Improved game flow
* Additional OOP concepts
* Further code refactoring
* Save/Load system
* More advanced game architecture

---

> This project is being developed step by step as a practical Python and OOP learning project.
