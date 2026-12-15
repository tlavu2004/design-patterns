# Strategy — Shipping fees

**Behavioral · Runnable example · Java and Python**

## Problem

All amounts are nonnegative integers in Vietnamese dong (VND). Standard shipping costs 30,000 VND and becomes free at a subtotal of 500,000 VND.

What totals do you expect for orders worth 499,999 and 500,000 VND?

## First attempt

```python
def total(subtotal):
    return subtotal + (0 if subtotal >= 500_000 else 30_000)
```

## Changed requirement

Now customers can choose express delivery. It always costs 50,000 VND, even when standard shipping would be free. Try an if/else solution first. Where would you edit it to support store pickup?

## Run and verify

From the repository root, enter `behavioral/strategy` and run either example with JDK 21 or Python 3.13.

```sh
cd behavioral/strategy
java java/Main.java
# Or
python python/main.py
```

Each prints `4 cases passed`. In [cases.csv](cases.csv), each row gives the shipping method, subtotal and expected total including shipping. Compare standard delivery at 499,999 and 500,000 VND. Spending one more dong reduces the total by 29,999 VND.

## Design and trade-offs

The caller selects a fee calculation by name. The checkout function receives that calculation and adds its result to the subtotal.

- [Java](java/Main.java) names the contract with the Shipping interface. Each lambda implements its fee method.
- [Python](python/main.py) accepts any callable matching the expected input and output types.

Adding a policy changes the lookup table. It leaves `total` alone. If you only have one stable rule, the original expression is easier to follow.

## Exercise

Append `pickup,120000,120000` to the CSV. Run the example and observe the unknown method error. Register a zero-fee policy without editing `total`. Both programs should print `5 cases passed` once you implement pickup in both languages.

For a second challenge, implement the same contract in TypeScript using a function type. Reuse the CSV.

## Review

Without opening the examples, sketch a checkout that lets customers choose between a fixed discount and a percentage discount. Who selects the rule? When would a single expression suffice? Record your answer in [Progress](../../PROGRESS.md#behavioral).
