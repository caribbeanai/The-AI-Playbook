"""Staff time for the arrival desk exercise. Author: Adrian Dunkley."""
from math import isfinite


def review(attempts, accepted, minutes):
    """Count all work, including time spent on unresolved cases."""
    if any(type(n) is not int for n in (attempts, accepted)):
        raise ValueError("Case counts must be whole numbers")
    if not 0 <= accepted <= attempts:
        raise ValueError("Check accepted and attempted case counts")
    if len(minutes) != 4 or any(type(n) not in (int, float) or
                                not isfinite(n) or n < 0 for n in minutes):
        raise ValueError("Supply preparation, draft, review and repair minutes")
    total = sum(minutes)
    return {"minutes": total, "open": attempts - accepted,
            "per_accepted": total / accepted if accepted else None}


def close_cases(minutes_per_call):
    if type(minutes_per_call) not in (int, float) or not isfinite(minutes_per_call) or minutes_per_call < 0:
        raise ValueError("Supply a nonnegative call duration")
    return review(10, 10, [12, 18, 22, 8 + 2 * minutes_per_call])


if __name__ == "__main__":
    print("Answer card", review(10, 10, [5, 45, 15, 5]))
    print("Before calls", review(10, 8, [12, 18, 22, 8]))
    for duration in (4, 5, 6):
        print("Two calls at", duration, "minutes each", close_cases(duration))
    assert review(10, 0, [1, 2, 3, 4])["per_accepted"] is None
    assert close_cases(6)["minutes"] == 72
    assert close_cases(5)["per_accepted"] == 7
    try:
        review(1, 2, [1, 2, 3, 4])
    except ValueError:
        pass
    else:
        raise AssertionError("Impossible counts were accepted")
