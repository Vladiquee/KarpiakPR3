class RuleBasedAgent:
    def __init__(self):
        # Словник правил
        self.rules = {
            'dirty': 'Прибрати',
            'at_left_and_clean': 'Рухатися вправо',
            'at_right_and_clean': 'Рухатися вліво'
        }

    def act(self, percepts):
        """Вибирає дію на основі правил."""
        current_location = percepts['location']
        current_state = percepts['state']

        # Правило 1: Якщо поточна клітинка брудна, то прибрати
        if current_state == 'dirty':
            return self.rules['dirty']
        
        # Правило 2: Якщо чисто і в лівій клітинці (A), рухатися вправо
        elif current_state == 'clean' and current_location == 'A':
            return self.rules['at_left_and_clean']
        
        # Правило 3: Якщо чисто і в правій клітинці (B), рухатися вліво
        elif current_state == 'clean' and current_location == 'B':
            return self.rules['at_right_and_clean']

        return 'Немає дії'