from typing import List, Optional, Tuple


def binary_search_upper_bound(arr:List[float], target: float) -> Tuple[int, Optional[float]]:
    left, right = 0, len(arr) - 1
    iterations = 0
    upper: Optional[float] = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] >= target:
            upper = arr[mid]
            right = mid - 1
        else:
            left = mid + 1 
    return iterations, upper


data = [0.5, 1.2, 2.0, 3.14, 4.8, 10.01]

print(binary_search_upper_bound(data, 3.14))
print(binary_search_upper_bound(data, 3.0)) 
print(binary_search_upper_bound(data, 11.0))
print(binary_search_upper_bound(data, 0.1))
