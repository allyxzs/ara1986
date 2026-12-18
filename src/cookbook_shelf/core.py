"""Cookbook collection, favorites and cooking-log organizer (core)."""

DEMO = {"books": 48, "favorites": 12, "cooked": 36, "capacity": 60, "wishlist": 5}


def _int(data, key, lo, hi):
    v = data.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or int(v) != v:
        raise ValueError(key + " must be an integer")
    v = int(v)
    if v < lo or v > hi:
        raise ValueError(f"{key} must be in [{lo}, {hi}]")
    return v


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    books = _int(data, "books", 1, 100000)
    favorites = _int(data, "favorites", 0, 100000)
    cooked = _int(data, "cooked", 0, 100000)
    capacity = _int(data, "capacity", 1, 100000)
    wishlist = _int(data, "wishlist", 0, 100000)
    if favorites > books:
        raise ValueError("favorites cannot exceed books")
    fill = round(100 * books / capacity, 1)
    free = capacity - books
    fav_share = round(100 * favorites / books, 1)
    per_book = round(cooked / books, 2)
    warnings = []
    if fill > 95:
        warnings.append("overfull")
    if wishlist > max(free, 0):
        warnings.append("wishlist_overflow")
    if cooked == 0:
        warnings.append("no_cooks")
    elif per_book < 0.5:
        warnings.append("low_rotation")
    if fav_share > 50:
        warnings.append("favorite_heavy")
    return {"books": books, "shelf_fill_pct": fill, "free_slots": free,
            "favorite_share_pct": fav_share, "cooks_per_book": per_book,
            "days_between_cooks": round(365 / cooked, 1) if cooked else 0,
            "years_full_rotation": round(books / cooked, 1) if cooked else 0,
            "warnings": warnings}
