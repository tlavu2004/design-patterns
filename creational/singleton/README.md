# Singleton — Store configuration

**Starter exercise.** The Java files are placeholders. There is no runnable demo yet.

A store loads its currency settings once. Two checkout screens should see the same settings object.

1. Implement an eagerly initialized Singleton in [Singleton.java](Singleton.java) using the package declared in [Main.java](Main.java).
2. Add a main method that obtains the instance twice and checks reference identity with `==`.
3. Introduce a second store that uses a different currency in the same process. Try passing a configuration object to each checkout instead.

Once implemented, compile and run from the repository root with JDK 21.

```sh
javac -d out creational/singleton/Singleton.java creational/singleton/Main.java
java -cp out creational.singleton.Main
```

Explain which version lets you test both stores independently and who controls the lifetime of each configuration.
