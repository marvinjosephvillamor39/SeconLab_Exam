import random

def generate_winning_numbers():
    return random.sample(range(1, 61), 6)

def check_player_card(winning_numbers, player_name, player_card):
    matched = [num for num in player_card if num in winning_numbers]

    matched_count = len(matched)

    if matched_count == 6:

        print(f"Jackpot! {player_name} matched all 6 numbers {matched}. You won a million pesos!")

    elif matched_count > 0:

        prize = matched_count * 1000

        print(f"{player_name} matched {matched_count} numbers {matched}. You won {prize} pesos!")

    else:

        print(f"{player_name} did not match any numbers.")

print("Wala natiwas Ma'am wala nakaya sa pawer")
