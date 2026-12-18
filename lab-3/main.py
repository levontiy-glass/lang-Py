from typing import Callable, Any, Dict
from collections import deque

# Вариант 2
left_leaf_default: Callable[[Any], Any] = lambda x: x * 3
right_leaf_default: Callable[[Any], Any] = lambda x: x + 4

def gen_bin_tree(
    height: int = 6,
    root: Any = 2,
    left_leaf: Callable[[Any], Any] = left_leaf_default,
    right_leaf: Callable[[Any], Any] = right_leaf_default
) -> Dict[str, Any]:
    """
    Нерекурсивно генерирует бинарное дерево в виде вложенного словаря.

    Параметры:
        height (int): глубина дерева (по умолчанию 6).
        root (Any): значение корневого элемента (по умолчанию 2).
        left_leaf (Callable): функция для вычисления значения левого потомка.
        right_leaf (Callable): функция для вычисления значения правого потомка.

    Возвращает:
        Dict[str, Any]: словарь с ключами 'value', 'left' и 'right'.
    """
    tree = {"value": root, "left": {}, "right": {}}
    
    if height == 0:
        return tree
    current_level = deque([tree])
    
    for _ in range(height):
        level_size = len(current_level)
        for _ in range(level_size):
            node = current_level.popleft()
            
            l_val = left_leaf(node["value"])
            r_val = right_leaf(node["value"])
            
            node["left"] = {"value": l_val, "left": {}, "right": {}}
            node["right"] = {"value": r_val, "left": {}, "right": {}}
            
            current_level.append(node["left"])
            current_level.append(node["right"])
            
    return tree