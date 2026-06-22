import os
from typing import Optional, Union

def sanitize_path(path: str, allow_absolute: bool = False) -> str:
    """
    Sanitize a file path to prevent directory traversal.

    Parameters
    ----------
    path : str
        The path to sanitize
    allow_absolute : bool
        Whether to allow absolute paths (default: False)

    Returns
    -------
    str
        The sanitized path

    Raises
    ------
    ValueError
        If the path contains directory traversal or is an unauthorized absolute path
    """
    if not path:
        return path

    # Check for directory traversal
    normalized_path = os.path.normpath(path)
    if ".." in normalized_path.split(os.path.sep):
        raise ValueError(f"Security Error: Directory traversal detected in path: {path}")

    # Check for absolute paths
    if not allow_absolute and os.path.isabs(path):
        raise ValueError(f"Security Error: Absolute paths are not allowed: {path}")

    return path

def validate_numeric(
    value: Union[int, float],
    name: str,
    min_val: Optional[Union[int, float]] = None,
    max_val: Optional[Union[int, float]] = None,
    must_be_positive: bool = True
):
    """
    Validate numeric parameters.

    Parameters
    ----------
    value : int or float
        The value to validate
    name : str
        Name of the parameter (for error messages)
    min_val : int or float, optional
        Minimum allowed value
    max_val : int or float, optional
        Maximum allowed value
    must_be_positive : bool
        If True, value must be > 0 (default: True)

    Raises
    ------
    ValueError
        If the value fails validation
    """
    if must_be_positive and value <= 0:
        raise ValueError(f"Security Error: {name} must be positive, got {value}")

    if min_val is not None and value < min_val:
        raise ValueError(f"Security Error: {name} must be at least {min_val}, got {value}")

    if max_val is not None and value > max_val:
        raise ValueError(f"Security Error: {name} must be no more than {max_val}, got {value}")

    return value
