from typing import Callable, Any, Dict

# Вар. 2
left_leaf_default: Callable[[Any], Any] = lambda x: x * 3
right_leaf_default: Callable[[Any], Any] = lambda x: x + 4

def gen_bin_tree(
    height: int = 6,
    root: Any = 2,
    left_leaf: Callable[[Any], Any] = left_leaf_default,
    right_leaf: Callable[[Any], Any] = right_leaf_default
) -> Dict[str, Any]:
    """
    Рекурсивно генерирует бинарное дерево в виде вложенного словаря.

    Параметры:
        height (int): глубина дерева (по умолчанию 6).
        root (Any): значение корневого элемента (по умолчанию 2).
        left_leaf (Callable): функция для вычисления значения левого потомка.
        right_leaf (Callable): функция для вычисления значения правого потомка.

    Возвращает:
        Dict[str, Any]: словарь с ключами 'value', 'left' и 'right'.
    """
    if height == 0:
        return {"value": root, "left": {}, "right": {}}
    
    return {
        "value": root,
        "left": gen_bin_tree(
            height=height - 1, 
            root=left_leaf(root), 
            left_leaf=left_leaf, 
            right_leaf=right_leaf
        ),
        "right": gen_bin_tree(
            height=height - 1, 
            root=right_leaf(root), 
            left_leaf=left_leaf, 
            right_leaf=right_leaf
        )
    }