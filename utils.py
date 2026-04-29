""" utils.py
Helper functions.
"""

def find_by_name(name, items):
    """Searches a list of items for one with a matching name thats given
    
    Args:

        name (string): The name to search for.
        items (list): A list of objects taht each have a 'name' attribute

    Returns:
        Object | None: The first matching item if found; otherwise, None
    """
    item = [item for item in items if item.name == name]

    if len(item) > 0:
        return item[0]
    
    return None