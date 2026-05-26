from __future__ import annotations

from email_validator import EmailNotValidError, validate_email


def validate_row(name: str | None, email: str | None, amount: str | None) -> list[str]:
    errors: list[str] = []

    if not name or not name.strip():
        errors.append("name is required")

    try:
        validate_email(email or "")
    except EmailNotValidError as exc:
        errors.append(f"email is invalid: {exc}")

    try:
        if amount is None or amount.strip() == "":
            raise ValueError("amount is required")
        float(amount)
    except ValueError as exc:
        errors.append(f"amount is invalid: {exc}")

    return errors
