"""
Wallet module for MoMo CLI simulation.
"""

import logging
import os
import re


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class InvalidAmountError(Exception):
    """Raised when transaction amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Represent a MoMo wallet."""

    HIGH_VALUE_LIMIT = 10_000_000

    def __init__(self):
        """Initialize wallet with zero balance."""
        self.balance = 0

    @staticmethod
    def validate_amount(amount):
        """
        Validate transaction amount.

        Args:
            amount (int): Transaction amount.

        Raises:
            InvalidAmountError: If amount <= 0.
        """
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )

    @staticmethod
    def validate_phone(phone):
        """
        Validate recipient phone number.

        Args:
            phone (str): Phone number.

        Raises:
            ValueError: If phone format is invalid.
        """
        if not re.fullmatch(r"\d{10}", phone):
            raise ValueError(
                "Phone number must contain exactly 10 digits."
            )

    def deposit(self, amount):
        """
        Deposit money into wallet.

        Args:
            amount (int): Amount to deposit.

        Returns:
            int: Current balance.
        """
        self.validate_amount(amount)

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

        return self.balance

    def transfer(self, phone, amount):
        """
        Transfer money to another phone number.

        Args:
            phone (str): Recipient phone number.
            amount (int): Amount to transfer.

        Returns:
            int: Remaining balance.

        Raises:
            InsufficientBalanceError
        """
        self.validate_phone(phone)
        self.validate_amount(amount)

        if amount > self.balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer {amount} VND "
                f"with balance {self.balance} VND."
            )

        if amount >= self.HIGH_VALUE_LIMIT:
            logging.warning(
                "High value transaction detected: "
                "%s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

        return self.balance

    def get_balance(self):
        """
        Get current balance.

        Returns:
            int: Current balance.
        """
        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )

        return self.balance


class TransactionLogger:

    LOG_FILE = "momo_transactions.log"

    @classmethod
    def read_last_five_events(cls):
        
        if not os.path.exists(cls.LOG_FILE):
            return []

        with open(
            cls.LOG_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            lines = file.readlines()

        return lines[-5:]