import heapq

def merge_k_lists(lists):
    """
    Функція для злиття k відсортованих списків в один відсортований список. 
    
    Args:
        lists: список відсортованих списків
    
    Returns:
        list: відсортований список з усіх елементів
    """
    # Мінімальна купа для зберігання елементів
    min_heap = []
    
    # Додаємо перший елемент з кожного списку в купу
    # Формат: (значення, індекс_списку, індекс_елемента)
    for i, lst in enumerate(lists):
        if lst:  # якщо список не порожній
            heapq.heappush(min_heap, (lst[0], i, 0))
    
    result = []
    
    # Поки купа не порожня
    while min_heap: 
        # Витягуємо найменший елемент
        value, list_idx, element_idx = heapq.heappop(min_heap)
        result.append(value)
        
        # Якщо в цьому списку є ще елементи, додаємо наступний
        if element_idx + 1 < len(lists[list_idx]):
            next_value = lists[list_idx][element_idx + 1]
            heapq.heappush(min_heap, (next_value, list_idx, element_idx + 1))
    
    return result


# Приклад використання
if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
    
    print("\n" + "="*50)
    print("Інші приклади:")
    
    # Приклад 2
    lists2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    merged_list2 = merge_k_lists(lists2)
    print(f"\nСписки: {lists2}")
    print(f"Об'єднаний список: {merged_list2}")
    
    # Приклад 3
    lists3 = [[1], [2], [3]]
    merged_list3 = merge_k_lists(lists3)
    print(f"\nСписки: {lists3}")
    print(f"Об'єднаний список: {merged_list3}")
    
    # Приклад 4 - з порожніми списками
    lists4 = [[1, 4, 5], [], [1, 3, 4], [2, 6]]
    merged_list4 = merge_k_lists(lists4)
    print(f"\nСписки: {lists4}")
    print(f"Об'єднаний список: {merged_list4}")