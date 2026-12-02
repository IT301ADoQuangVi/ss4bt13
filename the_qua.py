"""Đếm số cách ghép thẻ quà tặng để thanh toán trên ví MoMo."""


def clean_values(values):
    result = []
    for value in sorted(values):
        if isinstance(value, int) and value > 0:
            if not result or result[-1] != value:
                result.append(value)
    return result


def count_pay_ways_v1(amount, values):
    values = clean_values(values)
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    def count_from(index, remaining):
        if remaining == 0:
            return 1
        if remaining < 0 or index == len(values):
            return 0
        return count_from(index, remaining - values[index]) + count_from(
            index + 1, remaining
        )

    return count_from(0, amount)


def count_pay_ways_v2(amount, values):
    values = clean_values(values)
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    ways = [0] * (amount + 1)
    ways[0] = 1

    for value in values:
        for total in range(value, amount + 1):
            ways[total] += ways[total - value]

    return ways[amount]


def pay_ways_message(amount, values):
    if amount <= 0:
        return "Số tiền không hợp lệ."

    cleaned = clean_values(values)
    ways = count_pay_ways_v2(amount, cleaned)

    if ways == 0:
        return f"Không ghép được {amount} nghìn đồng từ các thẻ hiện có."

    values_text = ", ".join(str(value) for value in cleaned)
    return (
        f"Có {ways} cách ghép {amount} nghìn đồng "
        f"từ các thẻ {values_text}."
    )


if __name__ == "__main__":
    print(pay_ways_message(100, [10, 20, 50]))
    print(pay_ways_message(100, [50, 20, 10, 20]))
    print(pay_ways_message(35, [10, 20]))
    print(pay_ways_message(60, [0, -10, 20, 30]))
    print(pay_ways_message(0, [10, 20]))
    print(pay_ways_message(1000, [1, 2, 5, 10, 20, 50]))
