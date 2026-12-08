# FruitStand requirements and design decisions

## Problem statement

Create a `FruitStand` class that tracks how many apples and oranges a stand has. A new stand starts with zero of each. The stand supports buying fruit, selling fruit, and checking inventory. Write tests for these behaviors.

## Requirements

- The stand supports only apples and oranges.
- Buying fruit increases the count for that fruit by the amount purchased. Selling fruit decreases its count by the amount sold. Both operations leave the other fruit's count unchanged.
- Each purchase or sale requires a positive integer quantity. A sale may use the entire available stock.
- Buying or selling an unsupported fruit name, using a zero or negative integer quantity, or selling more than the available stock raises `ValueError`.
- Passing an argument of the wrong type raises `TypeError`. The fruit name must be a string and the quantity must be an integer. Boolean quantities also raise `TypeError`.
- Every failed operation preserves all fruit counts and, from Stage 2 onward, the cash balance.
- An inventory check returns a snapshot of both counts, including any count of zero. Editing the snapshot leaves the stand's stock unchanged.

## Proposed design

Each `FruitStand` creates its own `_inventory` dictionary initialized to `{"apple": 0, "orange": 0}`. In Stage 2, use the price table's fruit names to initialize these counts so each supported fruit has both prices.

Buying and selling use one private method to validate the fruit name and quantity. Selling also checks available stock. Each operation updates the selected count once, after all checks pass.

| Method | Behavior |
| --- | --- |
| `buy_fruit(fruit, amount)` | Validate the inputs and available cash, then add the fruit and deduct its total supplier cost. |
| `sell_fruit(fruit, amount)` | Validate the inputs and available stock, then remove the fruit and credit the total sale proceeds. |
| `get_inventory()` | Return a shallow copy of the entire inventory using `self._inventory.copy()`. |

## Stage 2 — Cash and pricing

Each stand starts with $100 (10,000 cents). Store the balance and all prices as integer cents. Multiply the unit price in cents by the whole-number quantity to calculate each transaction total exactly.

| Fruit | Supplier cost per fruit | Selling price per fruit |
| --- | ---: | ---: |
| Apple | $1.00 | $2.00 |
| Orange | $2.00 | $3.00 |

A purchase may spend the full available balance. If its total cost exceeds that balance, raise `ValueError` before changing cash or inventory. Sale proceeds are available for the next purchase.

## Acceptance tests

Complete the `FruitStand` implementation before writing the automated tests for the cases below.

- **Starting inventory.** A new stand reports zero apples and zero oranges.
- **Independent stands.** Create two stands and buy an apple at the first. Verify that the second still reports zero apples and zero oranges.
- **Inventory snapshot.** Buy one apple, retrieve the inventory, and set the snapshot's apple count to zero. Verify that a fresh inventory check still reports one apple and zero oranges.
- **Buying.** Buy three apples and two oranges. Verify both counts after each purchase.
- **Selling.** From three apples and two oranges, sell one apple. Verify that two apples and two oranges remain. Sell both oranges and verify that the inventory reports two apples and zero oranges.
- **Overselling.** With two apples in stock, attempting to sell three apples raises `ValueError`.
- **Invalid amounts.** Buying or selling zero or a negative integer quantity raises `ValueError`.
- **Unsupported fruit.** Buying or selling a pear raises `ValueError`.
- **Incorrect data types.** For both buying and selling, verify that a fractional quantity such as `1.5`, a string quantity such as `"2"`, a Boolean quantity (`True` or `False`), or a numeric fruit name raises `TypeError`. Vary one argument at a time.

For each invalid attempt, record both counts and the cash balance before the call. Verify that the call raises the specified exception and preserves all three values.

### Stage 2 acceptance cases

- **Pricing.** From $100, buy three apples and two oranges. The balance should be $97 after the apples and $93 after the oranges. Sell one apple and both oranges. The balance should rise to $95 and then $101, with two apples and zero oranges left.
- **Affordability.** Buy 50 oranges for exactly $100. At zero cash, buying one apple raises `ValueError` and preserves all 50 oranges, zero apples, and zero cash. Sell one orange and verify its $3 proceeds can fund three apples.
- **Independent balances.** A purchase at one stand leaves a second stand's starting balance at 10,000 cents.
