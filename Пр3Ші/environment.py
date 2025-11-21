class Environment:
    def __init__(self):
        self.location = 'A'  # Початкова локація
        # Початковий стан: А - брудно, B - чисто
        self.room_states = {'A': 'dirty', 'B': 'clean'}

    def get_percepts(self):
        """Повертає сприйняття для агента: де він і чи брудно там."""
        return {'location': self.location, 'state': self.room_states[self.location]}

    def execute_action(self, action):
        """Виконує дію, обрану агентом, і оновлює середовище."""
        if action == 'Прибрати':
            self.room_states[self.location] = 'clean'
            print(f"Агент прибрав клітинку {self.location}.")
        elif action == 'Рухатися вправо' and self.location == 'A':
            self.location = 'B'
            print("Агент перемістився вправо.")
        elif action == 'Рухатися вліво' and self.location == 'B':
            self.location = 'A'
            print("Агент перемістився вліво.")
    
    def is_clean(self):
        """Перевіряє, чи вся кімната чиста."""
        return all(state == 'clean' for state in self.room_states.values())