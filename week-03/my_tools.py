"""Small reusable helpers for the Ostad Module 03 assignment."""


def clean_amount(text):
    """Remove the taka sign, commas and surrounding spaces, then return a number."""
    cleaned_text = text.replace("৳", "").replace(",", "").strip()
    return float(cleaned_text)


def taka(amount):
    """Format a number as taka with exactly two decimal places."""
    return f"৳{amount:.2f}"


def read_lines(path):
    """Read a UTF-8 text file and return a list of its lines."""
    with open(path, "r", encoding="utf-8") as file:
        return file.readlines()


if __name__ == "__main__":
    print(clean_amount(" ৳ 1,240.50 "))  # 1240.5
    print(taka(1240.5))                 # ৳1240.50
