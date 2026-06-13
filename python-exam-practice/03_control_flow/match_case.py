# Topic: Match-case statement
# Source: TUTORIAL4.py, lines 313-322
# Purpose: Alternative to if/elif/else using match, case, and default case.
# Note: Original code/comments preserved. Only this header was added.

# Match-case statements --> Alternative to if-elif-else statements

def weekend_activity(day):
    match day:
        case "Saturday" | "Sunday":
            return "Relax and enjoy your weekend!"
        case "Friday":
            return "Get ready for the weekend!"
        case _:
            return "It's a weekday, time to work!"
