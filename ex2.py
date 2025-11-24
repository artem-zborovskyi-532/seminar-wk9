# Problem 2: Everybody knows the moon is made of cheese...
#     I am going back to France for the Christmas season, and I am aiming to bring lots of cheese
#     back to York. The problem is that I can only carry 𝑊 grams of cheese in my suitcase. I have
#     bought 𝑁 pieces of cheeses, each summarised buy a pair (𝑤𝑖 , 𝑝𝑖) where 𝑤𝑖 is the weight of that
#     piece of cheese in grams, and 𝑝𝑖 is the price I paid for that cheese. I want to pack my suitcase
#     with cheese (have a thought for my neighbours on the Eurostar), so the total weight of cheese
#     is less or equal to 𝑊, and I maximise the value of the content of my suitcase. Furthermore, I
#     am allowed to cut a piece of cheese into smaller portions to maximise my solution.
#     Design an algorithm that returns the maximum value I can get from the content of my suitcase.
#     For example, assuming I bought three loaves of cheese, a Beaufort (3000grams, £150), a Comte
#     (2000grams, £80) and a Tomme de Savoie (3000grams, £90), and a maximum weight
#     allowance for the suitcase equal to 6000grams. As I am allowed to cut a portion of a loaf, the
#     maximum value of my suitcase is 1 × 150 + 1 × 80 + 1/3 × 90 = 260. I can achieve the
#     maximum value by taking the entire Beaufort, the entire Comte and a third of the Tomme de
#     Savoie.

def cheese_packing(capacity:int, cheeses:list[tuple[int, int]]) -> float:
    cheeses = sorted(cheeses, key=lambda c: c[1] / c[0], reverse = True)
    total_value = 0.0

    for weight, price in cheeses:
        if capacity == 0:
            break

        if weight <= capacity:
            capacity -= weight
            total_value += price
        else:
            fraction = capacity / weight
            total_value += price * fraction
            capacity = 0

    return total_value

cheeses = [(3000, 150), (2000, 80), (3000, 90)]
print(cheese_packing(6000, cheeses))