from environment import Environment
from agent import RuleBasedAgent
import time

def main():
    # Ініціалізація середовища та агента
    env = Environment()
    agent = RuleBasedAgent()
    
    steps = 0
    max_steps = 10 # Ліміт кроків

    print("- Початок симуляції -")
    print(f"Початковий стан: {env.room_states}")

    # Головний цикл симуляції
    while not env.is_clean() and steps < max_steps:
        print(f"\nКрок {steps + 1}")
        
        # 1. Агент отримує сприйняття
        percepts = env.get_percepts()
        print(f"Сприйняття агента: {percepts}")
        
        # 2. Агент обирає дію
        action = agent.act(percepts)
        print(f"Агент вирішив: {action}")
        
        # 3. Агент виконує дію
        env.execute_action(action)
        
        steps += 1
        time.sleep(1) 

    print("\n Кінець симуляції ")
    if env.is_clean():
        print(f"Успіх! Кімната чиста. Витрачено кроків: {steps}")
    else:
        print("Ліміт кроків вичерпано. Кімната все ще брудна.")

if __name__ == "__main__":
    main()