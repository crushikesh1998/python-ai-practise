class cup:
    """Calculate a chai bill for a given number of cups."""

    BASE_PRICE = 15
    ADDON_PRICES = {
        "ginger": 5,
        "elaichi": 5,
        "masala": 8,
        "special": 10,
    }

    def calculate_bill(self, cups, *addons, **discount):
        if cups < 0:
            raise ValueError("cups cannot be negative")

        bill = cups * self.BASE_PRICE

        for addon in addons:
            if isinstance(addon, dict):
                for name, quantity in addon.items():
                    bill += self._addon_cost(name, quantity)
            else:
                bill += self._addon_cost(addon, cups)

        for name, amount in discount.items():
            if isinstance(amount, str) and amount.endswith("%"):
                bill -= bill * float(amount[:-1]) / 100
            else:
                bill -= float(amount)

        return max(0, round(bill, 2))

    def _addon_cost(self, name, quantity):
        name = str(name).lower()
        if name not in self.ADDON_PRICES:
            raise ValueError(f"unknown addon: {name}")
        return self.ADDON_PRICES[name] * quantity


def chai_stall(cups, *addons, **discount):
    """Return the total chai stall bill."""
    return cup().calculate_bill(cups, *addons, **discount)


chai = chai_stall(2)
print(chai)
    