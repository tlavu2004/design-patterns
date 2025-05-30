# Java Design Patterns – Practical Examples & Beyond

This repository contains practical and minimal Java implementations of common **Object-Oriented Design Patterns**, starting with the classic **Gang of Four (GoF)** patterns grouped by category: **Creational**, **Structural**, and **Behavioral**.

It is designed as a comprehensive resource that can be extended to include other categories of design patterns beyond GoF, such as concurrency patterns, architectural patterns, and enterprise patterns.

---

## 📁 Repository Structure

The patterns are organized by category into separate folders. Each pattern folder contains:
- Java source code (`.java`) – minimal setup, ready to run
- A `README.md` – describing the pattern’s intent, structure, use cases, and class diagrams (if applicable)

```
java-design-patterns/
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
├── concurrency/                  # future categories can be added here
├── architectural/
├── enterprise/
│
└── README.md ← (this file)
```

---

## 📌 Naming Conventions

- All directory names and file names use `kebab-case` and `PascalCase` respectively.
- Class names follow standard Java conventions.
- Each pattern folder may contain:
  - `PatternName.java` – core implementation
  - `Client.java` or `Main.java` – usage demo
  - `README.md` – documentation

---

## 🧠 Categories of Design Patterns Included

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

## 🚀 Future Extensions (Planned)

This repository is designed to grow. Possible future categories include:  
- **Concurrency Patterns** (e.g., Thread Pool, Future, Active Object)  
- **Architectural Patterns** (e.g., MVC, Microkernel, Event-Driven Architecture)  
- **Enterprise Patterns** (e.g., Repository, Unit of Work, Domain-Driven Design)  

Contributions and suggestions are very welcome!

---

## 🛠 Requirements

- Java 8+ (recommended Java 17 or later)  
- A Java IDE or command-line tools (`javac` + `java`)

---

## 💡 Contribution Guide

If you’d like to contribute:  
- Follow the existing structure and naming style  
- Add a clear `README.md` for any new pattern  
- Keep implementations minimal and focused on the core concept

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

## 📚 Learning Roadmap

See the full day-by-day learning plan in [`LEARNING_PLAN.md`](./LEARNING_PLAN.md), including:
- 6-week detailed plan
- Review days
- Refactor sessions
- Mini projects for practice

---

## 📜 License

MIT License. You’re free to use this code for learning, teaching, or production with attribution.

---

Happy coding and exploring design patterns! 🎯
