# 🧭 Java Design Patterns – Learning Roadmap (6 Weeks)

This is a **42-day learning plan** to master Java Object-Oriented Design Patterns, based on the **Gang of Four (GoF)** catalog.  
It covers all **23 classic patterns**, categorized into **Creational**, **Structural**, and **Behavioral** patterns.

Each day focuses on:
- 💡 Understanding the pattern (intent, structure, use cases)
- 👨‍💻 Writing Java code from scratch
- 🧪 Testing with a small usage demo
- 📘 Documenting it in a local `README.md`

---

## 📅 Weekly Overview

| Part | Week |           Focus            | Duration |
|------|------|----------------------------|----------|
| 1    | 1–2  | Creational Patterns        | 12 days  |
| 2    | 3–4  | Structural Patterns        | 12 days  |
| 3    | 5–6  | Behavioral Patterns        | 13 days  |
| 4    | 7    | Refactor, Standardize Docs | 4 days   |
| 5    | 8    | Mini Projects (Application)| 3 days   |
_(updating...)_

---

## 🗂️ Day-by-Day Breakdown

### ✅ Week 1–2: **Creational Patterns**
| Day   | Pattern          | Notes                              |
|-------|------------------|------------------------------------|
| 1     | Singleton        | Lazy & eager variants              |
| 2     | Factory Method   | + usage in frameworks              |
| 3     | Abstract Factory | Compare with Factory Method        |
| 4     | Builder          | Step Builder & Fluent API          |
| 5     | Prototype        | Deep vs shallow copy               |
| 6     | Object Pool      | Useful in resource reuse           |
| 7     | Review Part 1    | Recap 6 patterns                   |
| 8     | Practice + UML   | Draw diagrams (PlantUML)           |
| 9–10  | Pattern Quiz     | Self-test (flashcards / questions) |
| 11–12 | Doc refactor     | Update README in each folder       |

---

### ✅ Week 3–4: **Structural Patterns**
| Day   | Pattern          | Notes                                 |
|-------|------------------|---------------------------------------|
| 13    | Adapter          | Class & Object Adapter                |
| 14    | Bridge           | Decouple abstraction & implementation |
| 15    | Composite        | Tree structures                       |
| 16    | Decorator        | Chaining behaviors                    |
| 17    | Facade           | Simplified API                        |
| 18    | Proxy            | Static, dynamic, AOP context          |
| 19    | Flyweight        | Memory optimization                   |
| 20    | Review Part 2    | Recap 7 patterns                      |
| 21    | Practice UML     | Draw class diagrams                   |
| 22    | Compare real use | Explore in JDK/Spring                 |
| 23–24 | Consolidate Code | Refactor into same style              |

---

### ✅ Week 5–6: **Behavioral Patterns**
| Day | Pattern                    | Notes                             |
|-----|----------------------------|-----------------------------------|
| 25  | Chain of Responsibility    | Logging, filters                  |
| 26  | Command                    | Undo/Redo commands                |
| 27  | Interpreter                | Parsing expressions               |
| 28  | Iterator                   | Custom collection iterator        |
| 29  | Mediator                   | GUI, Chat system                  |
| 30  | Memento                    | Save/Restore state                |
| 31  | Observer                   | Event-driven systems              |
| 32  | State                      | FSM (finite state machine)        |
| 33  | Strategy + Template Method | Similar intent, same day          |
| 34  | Visitor                    | Operating over object structures  |
| 35  | Review Part 3              | Recap all 11 patterns             |
| 36  | Practice Day               | Build UML + micro demo            |
| 37  | Refactor                   | Align naming & structure          |

---

### ✅ Week 7: **Polish & Document**
| Day | Task                                                |
|-----|-----------------------------------------------------|
| 38  | Standardize folder names, Java file format          |
| 39  | Add class diagrams using PlantUML / Excalidraw      |
| 40  | Write group-level `README.md` (creational.md, etc.) |
| 41  | Final main `README.md` polish (structure, links)    |

---

### ✅ Week 8: **Mini Projects (Apply Patterns)**
| Day | Task                                                                     |
|-----|--------------------------------------------------------------------------|
| 42  | Project 1: Drawing App. Use: Command, Memento, State, Composite          |
| 43  | Project 2: Online Order System. Use: Strategy, Observer, Builder, Facade |
| 44  | Push final repo – Write showcase section in README                       |

---

## ✍️ Commit Message Convention

Follow the format:  
`[pattern-type] Implement <pattern-name>`  
`[docs] Add README for <pattern-name>`  
`[refactor] Improve code for <pattern-name>`  
`[project] Add mini project: <project-name>`

### ✅ Examples:
```bash
git commit -m "[creational] Implement Singleton pattern"
git commit -m "[docs] Add README for Factory Method"
git commit -m "[refactor] Rename class structure in Proxy"
git commit -m "[project] Add Drawing App using behavioral patterns"
```

---

## 📘 Tips for Success

- Focus on understanding why a pattern exists, not just how to write it.
- Keep code minimal – don’t over-engineer.
- Reuse `Client.java` to demo multiple variations.
- Comment differences between similar patterns (Factory vs Abstract Factory, Strategy vs State...)

---

## 📍 Reference
See `README.md` for full project structure and learning resources.

---

Happy learning! 🎉
This roadmap was created to be clear, achievable, and focused on practice-first mastery.
