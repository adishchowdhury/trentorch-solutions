from typing import Any


def is_truthy(value: Any) -> bool:
    """
    Return the truthiness of `value` exactly as Python's own
    rules would determine it (equivalent to bool(value), but
    implement the logic explicitly rather than calling bool()
    directly, handle None, numbers, strings, lists, tuples,
    dicts, and sets).
    """
    if value==False or value==None or value==0 or value==0.0 or value=="" or value==[] or value==() or value=={} or value==set():
        return False
    else:
        return True
    pass


def first_truthy(values: list) -> Any | None:
    """
    Return the first value in `values` that is truthy. If no
    value in the list is truthy, return None.
    Do not use Python's built-in `any()`, implement the scan
    explicitly using is_truthy-style checks.
    """
    for value in values:
        if bool(value)==True:
            return value

    return None
    
            
    pass
