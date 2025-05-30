# Java Design Patterns Collection

This repository contains practical and minimal Java implementations of the most common **Object-Oriented Design Patterns**, grouped by category: **Creational**, **Structural**, and **Behavioral**.

The goal is to provide:
- Simple, self-contained code examples for each pattern
- Clear and concise explanations of each pattern’s intent, structure, and real-world usage
- A base template for learning, teaching, or applying these patterns in real projects

---

## 📁 Repository Structure

The patterns are organized by category into separate folders. Each pattern contains:
- Java source code (`.java`) – with minimal setup, ready to run
- A `README.md` – describing the pattern’s intent, structure, use cases, and class diagram (if applicable)

```
design-patterns/
├── creational/
│ ├── singleton/
│ │ ├── Singleton.java
│ │ └── README.md
│ ├── factory-method/
│ ├── abstract-factory/
│ ├── builder/
│ ├── prototype/
│ └── object-pool/
│
├── structural/
│ ├── adapter/
│ ├── bridge/
│ ├── composite/
│ ├── decorator/
│ ├── facade/
│ ├── flyweight/
│ └── proxy/
│
├── behavioral/
│ ├── chain-of-responsibility/
│ ├── command/
│ ├── interpreter/
│ ├── iterator/
│ ├── mediator/
│ ├── memento/
│ ├── observer/
│ ├── state/
│ ├── strategy/
│ ├── template-method/
│ └── visitor/
│
└── README.md ← (this file)
```

---

## 📌 Naming Conventions

- All directory names and file names are in `kebab-case` and `PascalCase` respectively.
- Class names are aligned with standard Java conventions.
- Each pattern folder may contain:
  - `PatternName.java` – core implementation
  - `Client.java` or `Main.java` – usage demo
  - `README.md` – documentation

---

## 🧠 Categories of Design Patterns

### 1. Creational Patterns
Deal with object creation mechanisms:
- Singleton
- Factory Method
- Abstract Factory
- Builder
- Prototype
- Object Pool

### 2. Structural Patterns
Deal with object composition:
- Adapter
- Bridge
- Composite
- Decorator
- Facade
- Flyweight
- Proxy

### 3. Behavioral Patterns
Deal with object interaction and responsibility delegation:
- Chain of Responsibility
- Command
- Interpreter
- Iterator
- Mediator
- Memento
- Observer
- State
- Strategy
- Template Method
- Visitor

---

## 🛠 Requirements

- Java 8+ (recommend using Java 17 or later)
- A Java IDE or `javac + java` for command-line compilation

---

## 💡 Contribution Guide

If you’d like to contribute:
- Follow the structure and naming style used in this repo
- Add a clear `README.md` for any new pattern
- Keep implementations minimal and focused on the core idea

---

## 📖 References

The following books and online resources have been referenced or are highly recommended:

- **[Design Patterns: Elements of Reusable Object-Oriented Software](https://www.javier8a.com/itc/bd1/articulo.pdf)** – by Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides  
  The classic GoF book introducing 23 foundational object-oriented design patterns.

- **[Head First Design Patterns](http://bobzhang.dscloud.me/Calibre%20Library/Elisabeth%20Freeman/Head%20First%20Design%20Patterns%20%28194%29/Head%20First%20Design%20Patterns%20-%20Elisabeth%20Freeman.pdf)** – by Eric Freeman & Elisabeth Robson  
  A beginner-friendly and visual guide to understanding design patterns in Java.

- **[Refactoring Guru – Java Design Patterns](https://refactoring.guru/design-patterns/java)**  
  Well-structured explanations with code examples and UML for every GoF pattern.

- **[SourceMaking – Design Patterns](https://sourcemaking.com/design_patterns)**  
  Concise reference and discussion on classic design patterns and their variations.

- **[Viblo – Tổng hợp 23 mẫu Design Pattern cơ bản của GoF](https://viblo.asia/p/tong-hop-cac-bai-huong-dan-ve-design-pattern-23-mau-co-ban-cua-gof-3P0lPQPG5ox)**  
  A Vietnamese resource summarizing key design patterns with local insights.

- **[Oracle Java Documentation](https://docs.oracle.com/en/java/)**  
  Official documentation for Java language features and standard libraries.


---

## 📜 License

MIT License. You’re free to use this code in learning, teaching, or production with attribution.

---

Happy coding and exploring design patterns! 🎯
