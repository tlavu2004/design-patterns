# Singleton — Store configuration

**Creational · Starter exercise · Java**

## Problem

A store loads its currency settings once. Two checkout screens should see the same settings object.

## First attempt

Create one settings object at startup and pass it to both screens. Would two separately constructed objects with equal values pass a reference identity check?

## Changed requirement

Screens now load independently and need a common access point. Assume one store per process. Which component should create the settings?

## Run and verify

The files are placeholders. Implement an eager Singleton in [Singleton.java](Singleton.java) with a private constructor and a static accessor. In [Main.java](Main.java), obtain the instance twice. Print `same instance` if the references match with `==` and throw an AssertionError otherwise.

Once implemented, compile and run from the repository root with JDK 21.

```sh
javac -d out creational/singleton/Singleton.java creational/singleton/Main.java
java -cp out creational.singleton.Main
```

Expect `same instance`. As a negative check, try calling the private constructor from Main. Compilation should fail. Remove that call and rerun.

## Design and trade-offs

The class creates the instance at initialization. Callers gain a shared access point but depend on global state. Passing settings explicitly makes the dependency visible and lets each test choose its own settings.

## Exercise

Open two stores in the same process. Write a check that the first checkout still uses VND after the second opens with USD. Try the shared settings first, then pass a configuration per store. Verify that two screens in one store still share one object.

## Review

Sketch a multi-tenant application from memory. What should own each configuration, and when would a global instance get in the way? Record your answer in [Progress](../../PROGRESS.md#creational).
