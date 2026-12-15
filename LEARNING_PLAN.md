# Eight-week study plan

Use these 44 study sessions at your own pace. The day numbers count practice sessions, with breaks between them. The plan covers 23 GoF patterns plus Object Pool as an optional extension.

Start with the [Strategy walkthrough](behavioral/strategy/README.md) to learn the workflow. Use the [lesson index](README.md#lessons) to see which examples are available. For the other sessions, build your own example from the prompt.

Pick a primary language. On review days, repeat one exercise in another language and compare the design choices. Keep a short note on the requirement, the alternative you tried and the cost of the pattern.

After each session, update [Progress](PROGRESS.md). Use the session number even if you study out of order. Session 33 covers two patterns, so assess each separately. Record projects and review sessions in the [study log](PROGRESS.md#study-log).

## Week 1–2: **Creational Patterns**
| Day   | Pattern          | Notes                              |
|-------|------------------|------------------------------------|
| 1     | Singleton        | Lazy & eager variants              |
| 2     | Factory Method   | + usage in frameworks              |
| 3     | Abstract Factory | Compare with Factory Method        |
| 4     | Builder          | Step Builder & Fluent API          |
| 5     | Prototype        | Deep vs shallow copy               |
| 6     | Object Pool      | Optional extension outside the GoF catalog           |
| 7     | Review Part 1    | Recap 6 patterns                   |
| 8     | Practice + UML   | Draw diagrams (PlantUML)           |
| 9–10  | Pattern Quiz     | Self-test (flashcards / questions) |
| 11–12 | Doc refactor     | Update README in each folder       |

---

## Week 3–4: **Structural Patterns**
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

## Week 5–6: **Behavioral Patterns**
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

## Week 7: **Polish & Document**
| Day | Task                                                |
|-----|-----------------------------------------------------|
| 38  | Standardize folder names, Java file format          |
| 39  | Add class diagrams using PlantUML / Excalidraw      |
| 40  | Write group-level `README.md` (creational.md, etc.) |
| 41  | Final main `README.md` polish (structure, links)    |

---

## Week 8: **Mini Projects (Apply Patterns)**
| Day | Task                                                                     |
|-----|--------------------------------------------------------------------------|
| 42  | Project 1: Drawing App. Use: Command, Memento, State, Composite          |
| 43  | Project 2: Online Order System. Use: Strategy, Observer, Builder, Facade |
| 44  | Review both projects and document trade-offs                       |

---


## Final review

Choose one pattern from each project and remove it. What becomes simpler? Which change becomes harder? Record your answers alongside the test cases and run commands.

Use the [repository conventions](README.md#adding-a-lesson) when committing your work.
