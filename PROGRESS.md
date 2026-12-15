# Learning progress

Edit this file in Markdown. Each cell records your own work in one language. A runnable example alone earns no credit. If you prefer private notes, keep a copy outside the repository and pass its path to the summary command.

## After a session

1. Replace the dash in the relevant language column with the highest stage you can demonstrate.
2. Add a row to the [study log](#study-log). Include a test, commit or concrete observation, plus a question for next time.
3. Set a review date a few days ahead. On review, try a new scenario from memory. Clear the old date with a dash and log the result. Schedule another review if needed.

| Stage | Evidence |
| --- | --- |
| - | No work recorded |
| Read | Explain the problem and predict an outcome |
| Built | Write your own solution and pass the original cases |
| Applied | Pass a new case and explain the cost of the design |
| Reviewed | Solve a fresh variation from memory and justify when to skip the pattern |

For example, after adding pickup in Python and explaining the trade-off, enter `Applied` in the Strategy row under Python. Leave Java unchanged until you practice it.

## Summary

From the repository root, run `python tools/progress.py` with Python 3.10+ or use `python tools/progress.py path/to/copy.md`. No packages are required. You can also read and edit the tables without Python.

The summary counts each GoF pattern once at its highest recorded stage across languages. Built includes Applied and Reviewed. Object Pool is excluded. Sessions count distinct plan numbers in the log. Due dates use the local calendar.

## Creational

| Session | Pattern | Java | TypeScript | Go | Rust | Python |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Singleton](creational/singleton/README.md) | - | - | - | - | - |
| 2 | Factory Method | - | - | - | - | - |
| 3 | Abstract Factory | - | - | - | - | - |
| 4 | Builder | - | - | - | - | - |
| 5 | Prototype | - | - | - | - | - |

## Structural

| Session | Pattern | Java | TypeScript | Go | Rust | Python |
| --- | --- | --- | --- | --- | --- | --- |
| 13 | Adapter | - | - | - | - | - |
| 14 | Bridge | - | - | - | - | - |
| 15 | Composite | - | - | - | - | - |
| 16 | Decorator | - | - | - | - | - |
| 17 | Facade | - | - | - | - | - |
| 18 | Proxy | - | - | - | - | - |
| 19 | Flyweight | - | - | - | - | - |

## Behavioral

| Session | Pattern | Java | TypeScript | Go | Rust | Python |
| --- | --- | --- | --- | --- | --- | --- |
| 25 | Chain of Responsibility | - | - | - | - | - |
| 26 | Command | - | - | - | - | - |
| 27 | Interpreter | - | - | - | - | - |
| 28 | Iterator | - | - | - | - | - |
| 29 | Mediator | - | - | - | - | - |
| 30 | Memento | - | - | - | - | - |
| 31 | Observer | - | - | - | - | - |
| 32 | State | - | - | - | - | - |
| 33 | [Strategy](behavioral/strategy/README.md) | - | - | - | - | - |
| 33 | Template Method | - | - | - | - | - |
| 34 | Visitor | - | - | - | - | - |

## Optional

| Session | Pattern | Java | TypeScript | Go | Rust | Python |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | Object Pool | - | - | - | - | - |

## Study log

Use one session number from 1 to 44 per row. Repeat a number for separate attempts or languages. Use YYYY-MM-DD for dates and a dash for an unscheduled review. Replace the blank row when you begin.

Example entry

```text
| 2026-12-16 | 33 | Strategy / Python | Pickup passed all five cases. Who selects a discount rule? | 2026-12-19 |
```

| Date | Session | Topic / language | Evidence and next question | Review due |
| --- | --- | --- | --- | --- |
| - | - | - | - | - |
