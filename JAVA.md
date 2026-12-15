# Java practice notes

Start with the [Strategy lesson](behavioral/strategy/README.md). From the repository root, run the following commands with JDK 21 on your PATH.

```sh
java -version
cd behavioral/strategy
java java/Main.java
```

Java runs this single source file directly. The program reads the CSV from the current directory and prints `4 cases passed`. A mismatch raises an AssertionError with the input row and actual total.

## What to compare

- Replace the Shipping lambda with a named implementation. Does a class make the rule easier to explain?
- Replace the custom interface with LongUnaryOperator. Which version makes the units and purpose clearer?
- Compare the Java interface with the [Python callable](behavioral/strategy/python/main.py). What does each caller need to know?

For new examples, use PascalCase for class names and camelCase for methods. Document compilation separately for multi-file packages. Keep generated class files out of commits.

## Resources

- [Eight-week study plan](LEARNING_PLAN.md)
- [Java pattern examples](https://refactoring.guru/design-patterns/java)
- [Java documentation](https://docs.oracle.com/en/java/)
- *Design Patterns* by Gamma, Helm, Johnson and Vlissides
- *Head First Design Patterns* by Freeman and Robson
