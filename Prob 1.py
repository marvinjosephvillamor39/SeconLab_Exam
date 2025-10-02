class MatingGame:
    def __init__(self, your_name, partner_name):
        self.your_name = your_name
        self.partner_name = partner_name

    def remove_common_characters(self):
        your_name_list = list(self.your_name.lower().replace(" ", ""))
        partner_name_list = list(self.partner_name.lower().replace(" ", ""))

        for char in your_name_list[:]:
            if char in partner_name_list:
                your_name_list.remove(char)
                partner_name_list.remove(char)

        return len(your_name_list), len(partner_name_list)

    def flames_result(self, sum_count):
        flames = ['F', 'L', 'A', 'M', 'E', 'S']
        index = 0
        while len(flames) > 1:
            index = (index + sum_count - 1) % len(flames)
            flames.pop(index)
        return flames[0]

    def calculate(self):
        pass

class FlamesCalculator(MatingGame):
    def __init__(self, your_name, partner_name):
        super().__init__(your_name, partner_name)

    def calculate(self):
        remaining_your_name_count, remaining_partner_name_count = self.remove_common_characters()

        sum_count = remaining_your_name_count + remaining_partner_name_count
        print(f"Remaining characters for {self.your_name}: {remaining_your_name_count}")
        print(f"Remaining characters for {self.partner_name}: {remaining_partner_name_count}")
        print(f"Sum of remaining characters: {sum_count}")

        if sum_count == 0:
            return "Not compatible! Single forever </3"

        result = self.flames_result(sum_count)

        return self.get_relationship(result)

    def get_relationship(self, flames_char):
        relationships = {
            'F': 'Friendship',
            'L': 'Love',
            'A': 'Affection',
            'M': 'Marriage',
            'E': 'Enemy',
            'S': 'Sister'
        }
        return relationships.get(flames_char, "Unknown")

if __name__ == "__main__":
    your_name = input("Enter your name: ")
    partner_name = input("Enter your partner's name: ")

    game = FlamesCalculator(your_name, partner_name)

    result = game.calculate()
    print(f"FLAMES result: {result}")

