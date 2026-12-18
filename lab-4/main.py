import timeit
import matplotlib.pyplot as plt
from functools import wraps, lru_cache
from collections import deque
from typing import Callable, Any, Dict, Tuple


V2_ROOT = 2
V2_HEIGHT = 6
V2_LEFT = lambda x: x * 3
V2_RIGHT = lambda x: x + 4
V13_ROOT = 13
V13_HEIGHT = 3
V13_LEFT = lambda x: x + 1
V13_RIGHT = lambda x: x - 1

def gen_bin_tree_recursive(
    height: int = V2_HEIGHT,
    root: Any = V2_ROOT,
    left_leaf: Callable[[Any], Any] = V2_LEFT,
    right_leaf: Callable[[Any], Any] = V2_RIGHT
) -> Dict[str, Any]:
    """
    Рекурсивно генерирует бинарное дерево в виде вложенного словаря.
    """
    if height == 0:
        return {"value": root, "left": {}, "right": {}}
    return {
        "value": root,
        "left": gen_bin_tree_recursive(height - 1, left_leaf(root), left_leaf, right_leaf),
        "right": gen_bin_tree_recursive(height - 1, right_leaf(root), left_leaf, right_leaf)
    }


def gen_bin_tree_iterative(
    height: int = V2_HEIGHT,
    root: Any = V2_ROOT,
    left_leaf: Callable[[Any], Any] = V2_LEFT,
    right_leaf: Callable[[Any], Any] = V2_RIGHT
) -> Dict[str, Any]:
    """
    Нерекурсивно генерирует бинарное дерево в виде вложенного словаря (BFS).
    """
    tree = {"value": root, "left": {}, "right": {}}
    if height == 0:
        return tree

    queue = deque([(tree, root, height)])
    while queue:
        node, val, h = queue.popleft()
        if h == 0:
            continue
        
        l_val, r_val = left_leaf(val), right_leaf(val)
        node["left"] = {"value": l_val, "left": {}, "right": {}}
        node["right"] = {"value": r_val, "left": {}, "right": {}}
        
        queue.append((node["left"], l_val, h - 1))
        queue.append((node["right"], r_val, h - 1))
    return tree

def memoize(func: Callable) -> Callable:
    """
    Декоратор для мемоизации результатов вызова функции.
    Сохраняет __name__ и __doc__ с помощью functools.wraps.
    Предоставляет методы cache_clear() и cache_info().
    """
    cache: Dict[Tuple, Any] = {}
    hits = 0
    misses = 0

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal hits, misses
        key = (args, tuple(sorted(kwargs.items())))
        
        if key in cache:
            hits += 1
            return cache[key]
        
        misses += 1
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    def cache_clear() -> None:
        nonlocal hits, misses
        cache.clear()
        hits = 0
        misses = 0

    def cache_info() -> str:
        return f"hits={hits}, misses={misses}, size={len(cache)}"

    wrapper.cache_clear = cache_clear
    wrapper.cache_info = cache_info
    return wrapper

@memoize
def gen_bin_tree_recursive_memo(
    height: int = V2_HEIGHT,
    root: Any = V2_ROOT,
    left_leaf: Callable[[Any], Any] = V2_LEFT,
    right_leaf: Callable[[Any], Any] = V2_RIGHT
) -> Dict[str, Any]:
    """Рекурсивная генерация дерева с кэшированием через декоратор @memoize."""
    if height == 0:
        return {"value": root, "left": {}, "right": {}}
    return {
        "value": root,
        "left": gen_bin_tree_recursive_memo(height - 1, left_leaf(root), left_leaf, right_leaf),
        "right": gen_bin_tree_recursive_memo(height - 1, right_leaf(root), left_leaf, right_leaf)
    }


def gen_bin_tree_iterative_memo(
    height: int = V2_HEIGHT,
    root: Any = V2_ROOT,
    left_leaf: Callable[[Any], Any] = V2_LEFT,
    right_leaf: Callable[[Any], Any] = V2_RIGHT
) -> Dict[str, Any]:
    """
    Нерекурсивная генерация дерева с внутренним кэшем.
    Поддерево с одной и той же парой (значение, высота) строится один раз.
    """
    cache: Dict[Tuple[Any, int], Dict[str, Any]] = {}
    
    tree = {"value": root, "left": {}, "right": {}}
    if height == 0:
        return tree

    queue = deque([(tree, root, height)])
    cache[(root, height)] = tree

    while queue:
        node, val, h = queue.popleft()
        if h == 0:
            continue
        
        l_val, r_val = left_leaf(val), right_leaf(val)
        l_key, r_key = (l_val, h - 1), (r_val, h - 1)

        if l_key in cache:
            node["left"] = cache[l_key]
        else:
            l_node = {"value": l_val, "left": {}, "right": {}}
            cache[l_key] = l_node
            node["left"] = l_node
            queue.append((l_node, l_val, h - 1))

        if r_key in cache:
            node["right"] = cache[r_key]
        else:
            r_node = {"value": r_val, "left": {}, "right": {}}
            cache[r_key] = r_node
            node["right"] = r_node
            queue.append((r_node, r_val, h - 1))
            
    return tree

@lru_cache(maxsize=None)
def gen_bin_tree_recursive_lru(
    height: int = V2_HEIGHT,
    root: Any = V2_ROOT,
    left_leaf: Callable[[Any], Any] = V2_LEFT,
    right_leaf: Callable[[Any], Any] = V2_RIGHT
) -> Dict[str, Any]:
    """Рекурсивная генерация дерева с кэшированием через functools.lru_cache."""
    if height == 0:
        return {"value": root, "left": {}, "right": {}}
    return {
        "value": root,
        "left": gen_bin_tree_recursive_lru(height - 1, left_leaf(root), left_leaf, right_leaf),
        "right": gen_bin_tree_recursive_lru(height - 1, right_leaf(root), left_leaf, right_leaf)
    }

def run_benchmarks():
    """Проводит замеры времени и строит графики для Вариантов 2 и 13."""
    variants = {
        "Variant 2 (x*3, x+4)": (V2_ROOT, V2_LEFT, V2_RIGHT),
        "Variant 13 (x+1, x-1)": (V13_ROOT, V13_LEFT, V13_RIGHT)
    }
    
    heights = [2, 4, 6, 8, 10, 12, 14]
    
    results = {v_name: {"single": {}, "repeat": {}} for v_name in variants}

    for v_name, (def_root) in variants.items():
        for h in heights:
            setup_single = f"""
from main import gen_bin_tree_recursive, gen_bin_tree_recursive_memo, gen_bin_tree_iterative_memo, gen_bin_tree_recursive_lru
gen_bin_tree_recursive_memo.cache_clear()
gen_bin_tree_recursive_lru.cache_clear()
"""
            stmt_single = f"""
gen_bin_tree_recursive(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_recursive_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_iterative_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_recursive_lru(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
"""
            setup_repeat = f"""
from main import gen_bin_tree_recursive_memo, gen_bin_tree_iterative_memo, gen_bin_tree_recursive_lru
# Предварительно заполняем кэш
gen_bin_tree_recursive_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_iterative_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_recursive_lru(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
"""
            stmt_repeat = f"""
gen_bin_tree_recursive_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_iterative_memo(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
gen_bin_tree_recursive_lru(height={h}, root={def_root}, left_leaf=l_func, right_leaf=r_func)
"""
            t_single = timeit.timeit(stmt_single, setup=setup_single, number=5) / 5
            t_repeat = timeit.timeit(stmt_repeat, setup=setup_repeat, number=5) / 5
            
            results[v_name]["single"][h] = t_single
            results[v_name]["repeat"][h] = t_repeat
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Сравнение времени построения бинарного дерева", fontsize=16)

    for idx, (v_name, data) in enumerate(results.items()):
        row = idx // 2
        col = idx % 2
        
        h_vals = list(data["single"].keys())
        ax = axes[row, col]
        ax.plot(h_vals, [data["single"][h] for h in h_vals], marker='o', label="Single Build (All)")
        ax.plot(h_vals, [data["repeat"][h] for h in h_vals], marker='s', label="Repeated Call (Memoized only)")
        
        ax.set_title(v_name)
        ax.set_xlabel("Height")
        ax.set_ylabel("Time (seconds)")
        ax.legend()
        ax.grid(True)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_benchmarks()
    print("Модуль main.py загружен успешно.")