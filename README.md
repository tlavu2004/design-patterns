# Design Patterns

Practice one design decision at a time. Each lesson starts with a small problem and a change in requirements. Implementations in different languages share the same examples so you can compare their behavior.

## Quick start

Choose **one** runtime for the first lesson. The examples have been tested with JDK 21 and Python 3.13. No third-party packages are required.

If you already have a checkout, start at the repository root and skip the clone step.

```sh
git clone https://github.com/tlavu2004/design-patterns.git
cd design-patterns
```

Read the [shipping problem](behavioral/strategy/README.md) and predict the total for a standard order worth 500,000 VND. Then run either command from the lesson directory.

```sh
cd behavioral/strategy
java java/Main.java
# Or use Python
python python/main.py
```

Each command should print `4 cases passed`. If the program cannot find `cases.csv`, check that you are in the directory containing that file. On systems where Python is installed as `python3`, use that command instead.

## Lessons

| Pattern | Design question | Status |
| --- | --- | --- |
| [Strategy](behavioral/strategy/README.md) | How can checkout support new shipping policies without changing the total calculation? | [Java](behavioral/strategy/java/Main.java) and [Python](behavioral/strategy/python/main.py) runnable |
| [Singleton](creational/singleton/README.md) | When should two callers share the same instance? | Java starter exercise |

## How to study

Open the [study plan](LEARNING_PLAN.md) to choose a session and the [progress tracker](PROGRESS.md) to record your work. The lesson table above describes available code. Your tracker starts blank.

1. Read the problem and write the simplest solution you can before opening the example.
2. Apply the new requirement. Mark the lines you had to change.
3. Run the shared cases. Compare your solution with one implementation and explain where the decision now lives.
4. Try the exercise. Add a failing case first, then make it pass without breaking the original cases.
5. Revisit the problem a few days later in a second language. Explain when you would keep the simpler design.

For a short path, start with Strategy, then explore Adapter, Decorator, Observer, Factory Method and Singleton. The [eight-week plan](LEARNING_PLAN.md) includes practice prompts for all 23 GoF patterns, including lessons still to be written.

## Adding a lesson

Copy the [lesson template](templates/lesson/README.md) into the pattern directory as `README.md`. Replace the prompts, add a row to [Lessons](#lessons) and link the pattern name in [Progress](PROGRESS.md). Keep starter exercises clearly labeled until the commands work.

Use `<category>/<pattern>/<language>/`, for example `behavioral/strategy/python/`. Choose `creational`, `structural` or `behavioral` and use kebab-case for pattern names. Keep the problem, trade-offs, exercise and shared cases at the pattern level.

Add a language directory when you have code to run. For TypeScript, Go or Rust, use `typescript/`, `go/` or `rust/`. Follow the language's conventions, document the toolchain and run command, and check the same inputs and outputs. See the [Java notes](JAVA.md) for Java-specific guidance.

Use Conventional Commits with a scope, for example `feat(strategy): add Go shipping policies` or `docs(roadmap): revise review exercises`.

## Further reading

- [Design Patterns in Vietnamese](https://github.com/nguyenphuc22/Design-Patterns)
- [Refactoring Guru pattern catalog](https://refactoring.guru/design-patterns/catalog)
- [Java Design Patterns](https://java-design-patterns.com/patterns/) — Explore patterns through Java examples and use cases.
- [TypeScript Design Patterns](https://refactoring.guru/design-patterns/typescript) — See how TypeScript interfaces and classes express classic patterns.
- [Go Design Patterns](https://refactoring.guru/design-patterns/go) — Explore how Go uses structs and interfaces to implement patterns.
- [Python Design Patterns](https://python-patterns.guide/) — Compare classic patterns with idiomatic Python solutions.
- [Rust Design Patterns](https://rust-unofficial.github.io/patterns/) — Explore Rust idioms, design patterns and common pitfalls.

## License

MIT License.
