import heapq

def minimize_cable_cost(cables):
    """
    Функція для мінімізації витрат на об'єднання кабелів. 
    
    Args:
        cables: список довжин кабелів
    
    Returns:
        tuple: (загальні витрати, історія об'єднань)
    """
    if not cables:
        return 0, []
    
    if len(cables) == 1:
        return 0, []
    
    # Створюємо мінімальну купу з довжин кабелів
    heapq.heapify(cables)
    
    total_cost = 0
    history = []
    
    # Поки в купі більше одного кабеля
    while len(cables) > 1:
        # Витягуємо два найкоротші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Вартість з'єднання
        cost = first + second
        total_cost += cost
        
        # Зберігаємо історію для наочності
        history.append(f"З'єднуємо {first} та {second}, витрати: {cost}")
        
        # Додаємо новий кабель назад у купу
        heapq. heappush(cables, cost)
    
    return total_cost, history


# Приклад використання
if __name__ == "__main__": 
    cables = [4, 3, 2, 6]
    print(f"Довжини кабелів: {cables}")
    print()
    
    total_cost, history = minimize_cable_cost(cables. copy())
    
    print("Історія об'єднань:")
    for step in history:
        print(step)
    
    print(f"\nЗагальні мінімальні витрати:  {total_cost}")
    
    print("\n" + "="*50)
    print("Інший приклад:")
    cables2 = [5, 4, 2, 8]
    print(f"Довжини кабелів:  {cables2}")
    total_cost2, history2 = minimize_cable_cost(cables2.copy())
    
    print("\nІсторія об'єднань:")
    for step in history2:
        print(step)
    
    print(f"\nЗагальні мінімальні витрати: {total_cost2}")