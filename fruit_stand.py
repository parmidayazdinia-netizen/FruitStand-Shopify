_PRICES_IN_CENTS = {
    "apple": {"supplier": 100, "retail": 200},
    "orange": {"supplier": 200, "retail": 300},
}


class FruitStand:
    """Track the inventory and cash balance of one fruit stand."""

    def __init__(self) -> None:
        self._inventory = {fruit: 0 for fruit in _PRICES_IN_CENTS}
        self._balance_cents = 10_000

    def buy_fruit(self, fruit: str, amount: int) -> None:
        self._validate_transaction(fruit, amount)
        total_cost = _PRICES_IN_CENTS[fruit]["supplier"] * amount
        if total_cost > self._balance_cents:
            raise ValueError("Purchase exceeds the available cash balance.")
        self._inventory[fruit] += amount
        self._balance_cents -= total_cost

    def sell_fruit(self, fruit: str, amount: int) -> None:
        self._validate_transaction(fruit, amount)
        if amount > self._inventory[fruit]:
            raise ValueError(f"Sale exceeds available stock for {fruit}.")
        sale_proceeds = _PRICES_IN_CENTS[fruit]["retail"] * amount
        self._inventory[fruit] -= amount
        self._balance_cents += sale_proceeds

    def get_balance_cents(self) -> int:
        return self._balance_cents

    def get_inventory(self) -> dict[str, int]:
        return self._inventory.copy()

    def _validate_transaction(self, fruit: str, amount: int) -> None:
        if not isinstance(fruit, str):
            raise TypeError("Fruit name must be a string.")
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("Amount must be an integer.")
        if fruit not in self._inventory:
            raise ValueError(f"Unsupported fruit: {fruit}.")
        if amount <= 0:
            raise ValueError("Amount must be positive.")
