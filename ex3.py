# Problem 3: Sacrebleu! No wine with my cheese?
    # Being back in York with my cheese, I thought it would be nice to have some wine with it. I
    # have asked my family to send me some bottles of wine in a parcel. My family bought several
    # bottles, each bottle 𝑣𝑖 containing a volume of wine 𝑞𝑖 in centilitres and having a price per litre
    # 𝑝𝑖 (in euros). This time we cannot put a portion of a bottle in the parcel, either we put the whole
    # bottle in, or we don't.
    # The quantity 𝑞𝑖 may differ from one bottle to another. For example, a bottle of size “Chopine”
    # contains 25cl while a “Melchior” contains 1800cl (yes you read right 18 litres) and a Magnum
    # contains 150cl. For simplicity, we assume that one litre of wine weighs one kilogram and we
    # ignore the weight of the glass bottle. Again, I would like to optimize my parcel to achieve the
    # highest possible value in Euros given a maximum allowance 𝑊 in grams.
    # Could we reuse the algorithm from problems 1 or 2? If not, why (give a counter example)?
    # If none of them are suitable, could you design another algorithm that will provide the correct
    # answer?

def wine_packing(capacity:int, wines:list[tuple[int, int]]) -> float:
    memo = {}

    for (weight, price) in wines:
        new_memo = memo.copy()

        for w, current_price in memo.items():
            new_weight = w + weight

            if new_weight <= capacity:
                new_price = current_price + price

                if new_weight not in new_memo or new_price > new_memo[new_weight]:
                    new_memo[new_weight] = new_price

        memo = new_memo

    return max(memo.values())