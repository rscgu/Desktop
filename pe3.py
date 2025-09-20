def encode(input_text, shift):
    """
    Create an encoding function called encode that takes two arguments:
    input_text, which is the text to be encrypted, and
    shift, which is the number of places to shift along the alphabet to where the replacing letter resides. The function should return a tuple that consists of two items:
    1. a list of all lowercase letters of the English alphabet, and
    2. the encoded text
    Example function calls and expected output are shown below:
    encode ("a", 3) # should return ([" a" , "b" , ... "z"] , "d")
    encode (" abc", 4 ) # should return ([" a" , "b" , ... "z"] , " efg ") encode (" xyz", 3 ) # should return ([" a" , "b" , ... "z"] , " abc ") encode ("j!K,2?", 3) # should return ([" a" , "b" , ... "z"] , "m!n,2 ?")
    """
    # Create the alphabet list
    alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1)]

    # Encode the input text
    encoded_text = ""
    for char in input_text:
        if char.isalpha():
            # Determine if character is uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            # Apply shift and wrap around alphabet
            shifted = (ord(char) - base + shift) % 26 + base
            encoded_text += chr(shifted)
        else:
            # Keep non-letter characters unchanged
            encoded_text += char

    return (alphabet, encoded_text)

def decode(input_text, shift):
    """
    Decode function that takes input_text and shift as arguments.
    Returns only the decoded text (shifts in the opposite direction of encode).
    """
    # Decode the input text by using negative shift
    decoded_text = ""
    for char in input_text:
        if char.isalpha():
            # Determine if character is uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            # Apply negative shift (opposite of encode) and wrap around alphabet
            shifted = (ord(char) - base - shift) % 26 + base
            decoded_text += chr(shifted)
        else:
            # Keep non-letter characters unchanged
            decoded_text += char

    return decoded_text

import datetime

class BankAccount:
    """
    A BankAccount class that manages account operations with validation rules.
    """

    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        """
        Initialize BankAccount with owner details and account information.

        Args:
            name (str): Owner's name (default: "Rainy")
            ID (str): Alphanumeric ID (default: "1234")
            creation_date (datetime.date): Date of account creation (default: today)
            balance (float): Account balance (default: 0)
        """
        self.name = name
        self.ID = ID

        # Handle creation_date
        if creation_date is None:
            self.creation_date = datetime.date.today()
        else:
            self.creation_date = creation_date
            # Check if creation_date is in the future
            if self.creation_date > datetime.date.today():
                raise Exception("Creation date cannot be a future date")

        self.balance = balance

    def deposit(self, amount):
        """
        Deposit money into the account.

        Args:
            amount (float): Amount to deposit (must be positive)

        Raises:
            Exception: If amount is negative
        """
        if amount < 0:
            raise Exception("Deposit amount cannot be negative")

        self.balance += amount
        print(f"Deposit successful! New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        """
        Withdraw money from the account.

        Args:
            amount (float): Amount to withdraw
        """
        if amount < 0:
            print("Withdrawal amount cannot be negative")
            return

        if amount > self.balance:
            print("Insufficient funds")
            return

        self.balance -= amount
        print(f"Withdrawal successful! New balance: ${self.balance:.2f}")

    def view_balance(self):
        """
        Display the current account balance.
        """
        print(f"Account Balance: ${self.balance:.2f}")
        return self.balance

class SavingsAccount(BankAccount):
    """
    A subclass of BankAccount with additional restrictions for savings accounts.
    """

    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        """
        Initialize SavingsAccount with same parameters as BankAccount.
        """
        super().__init__(name, ID, creation_date, balance)

    def withdraw(self, amount):
        """
        Withdraw money from the savings account with additional restrictions:
        - Account must be at least 180 days old
        - No overdrafts allowed (balance cannot go negative)
        """
        if amount < 0:
            print("Withdrawal amount cannot be negative")
            return

        # Check if account is at least 180 days old
        days_since_creation = (datetime.date.today() - self.creation_date).days
        if days_since_creation < 180:
            print(f"Withdrawal denied! Account must be at least 180 days old. Current age: {days_since_creation} days")
            return

        # Check for overdraft
        if amount > self.balance:
            print("Withdrawal denied! Overdrafts are not permitted in savings accounts")
            return

        # Perform withdrawal
        self.balance -= amount
        print(f"Withdrawal successful! New balance: ${self.balance:.2f}")

    def get_account_age(self):
        """
        Get the age of the account in days.
        """
        days_since_creation = (datetime.date.today() - self.creation_date).days
        return days_since_creation

class CheckingAccount(BankAccount):
    """
    A subclass of BankAccount with overdraft capabilities for checking accounts.
    Overdrafts are permitted but incur a $30 fee each time.
    """

    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        """
        Initialize CheckingAccount with same parameters as BankAccount.
        """
        super().__init__(name, ID, creation_date, balance)

    def withdraw(self, amount):
        """
        Withdraw money from the checking account with overdraft support:
        - Overdrafts are allowed but incur a $30 fee
        - Negative withdrawal amounts are not allowed
        """
        if amount < 0:
            print("Withdrawal amount cannot be negative")
            return

        # Check if withdrawal would result in overdraft
        if amount > self.balance:
            # Calculate overdraft amount and apply $30 fee
            overdraft_amount = amount - self.balance
            self.balance = self.balance - amount - 30  # Subtract withdrawal + fee
            print(f"Overdraft withdrawal successful! Fee of $30 applied. New balance: ${self.balance:.2f}")
        else:
            # Normal withdrawal
            self.balance -= amount
            print(f"Withdrawal successful! New balance: ${self.balance:.2f}")

# Test cases
if __name__ == "__main__":
    print("Encode Tests:")
    print("Test 1:", encode("a", 3))  # Should return (['a', 'b', ..., 'z'], 'd')
    print("Test 2:", encode("abc", 4))  # Should return (['a', 'b', ..., 'z'], 'efg')
    print("Test 3:", encode("xyz", 3))  # Should return (['a', 'b', ..., 'z'], 'abc')
    print("Test 4:", encode("j!K,2?", 3))  # Should return (['a', 'b', ..., 'z'], 'm!N,2?')

    print("\nDecode Tests:")
    print("Test 1:", decode("d", 3))  # Should return "a"
    print("Test 2:", decode("efg", 4))  # Should return "abc"
    print("Test 3:", decode("abc", 3))  # Should return "xyz"
    print("Test 4:", decode("m!n,2?", 3))  # Should return "j!K,2?"

    print("\n=== BankAccount Class Tests ===\n")

    # Test 1: Default initialization
    print("Test 1: Default BankAccount")
    account1 = BankAccount()
    print(f"Name: {account1.name}")
    print(f"ID: {account1.ID}")
    print(f"Creation Date: {account1.creation_date}")
    print(f"Balance: ${account1.balance}")
    print()

    # Test 2: Custom initialization
    print("Test 2: Custom BankAccount")
    account2 = BankAccount("John Doe", "ABCD5678", datetime.date(2023, 5, 15), 1000.0)
    print(f"Name: {account2.name}")
    print(f"ID: {account2.ID}")
    print(f"Creation Date: {account2.creation_date}")
    print(f"Balance: ${account2.balance}")
    print()

    # Test 3: Deposit operations
    print("Test 3: Deposit operations")
    account1.deposit(500.0)
    account1.deposit(250.75)
    print()

    # Test 4: Withdraw operations
    print("Test 4: Withdraw operations")
    account1.withdraw(200.0)
    account1.withdraw(1000.0)  # Should show insufficient funds
    print()

    # Test 5: View balance
    print("Test 5: View balance")
    account1.view_balance()
    print()

    # Test 6: Error cases
    print("Test 6: Error handling")
    try:
        # Future date should raise exception
        future_account = BankAccount(creation_date=datetime.date(2025, 12, 31))
    except Exception as e:
        print(f"Future date error: {e}")

    try:
        # Negative deposit should raise exception
        account1.deposit(-100.0)
    except Exception as e:
        print(f"Negative deposit error: {e}")

    try:
        # Negative withdrawal should be handled
        account1.withdraw(-50.0)
    except Exception as e:
        print(f"Negative withdrawal error: {e}")

    print("\n=== SavingsAccount Class Tests ===\n")

    # Test 1: Default SavingsAccount
    print("Test 1: Default SavingsAccount")
    savings1 = SavingsAccount()
    print(f"Name: {savings1.name}")
    print(f"ID: {savings1.ID}")
    print(f"Creation Date: {savings1.creation_date}")
    print(f"Balance: ${savings1.balance}")
    print(f"Account Age: {savings1.get_account_age()} days")
    print()

    # Test 2: Custom SavingsAccount
    print("Test 2: Custom SavingsAccount")
    savings2 = SavingsAccount("Jane Smith", "SAV98765", datetime.date(2023, 1, 1), 5000.0)
    print(f"Name: {savings2.name}")
    print(f"ID: {savings2.ID}")
    print(f"Creation Date: {savings2.creation_date}")
    print(f"Balance: ${savings2.balance}")
    print(f"Account Age: {savings2.get_account_age()} days")
    print()

    # Test 3: Deposit operations (should work same as BankAccount)
    print("Test 3: Deposit operations")
    savings1.deposit(1000.0)
    savings1.deposit(500.50)
    print()

    # Test 4: Withdrawal attempts
    print("Test 4: Withdrawal attempts")

    # Try to withdraw from new account (should be denied - too young)
    print("Attempting withdrawal from new account:")
    savings1.withdraw(200.0)

    # Try to withdraw more than balance (should be denied - overdraft)
    print("\nAttempting overdraft withdrawal:")
    savings1.withdraw(2000.0)

    # Try valid withdrawal
    print("\nAttempting valid withdrawal:")
    savings1.withdraw(300.0)
    print()

    # Test 5: View balance
    print("Test 5: View balance")
    savings1.view_balance()
    print()

    # Test 6: Test with older account
    print("Test 6: Testing with older account")
    old_savings = SavingsAccount("Old Timer", "OLD123", datetime.date(2023, 1, 1), 2000.0)
    print(f"Account age: {old_savings.get_account_age()} days")
    print("Attempting withdrawal from old account:")
    old_savings.withdraw(500.0)
    print(f"Final balance: ${old_savings.balance:.2f}")

    print("\n=== CheckingAccount Class Tests ===\n")

    # Test 1: Default CheckingAccount
    print("Test 1: Default CheckingAccount")
    checking1 = CheckingAccount()
    print(f"Name: {checking1.name}")
    print(f"ID: {checking1.ID}")
    print(f"Creation Date: {checking1.creation_date}")
    print(f"Balance: ${checking1.balance}")
    print()

    # Test 2: Custom CheckingAccount
    print("Test 2: Custom CheckingAccount")
    checking2 = CheckingAccount("Bob Wilson", "CHK45678", datetime.date(2023, 3, 10), 1500.0)
    print(f"Name: {checking2.name}")
    print(f"ID: {checking2.ID}")
    print(f"Creation Date: {checking2.creation_date}")
    print(f"Balance: ${checking2.balance}")
    print()

    # Test 3: Deposit operations
    print("Test 3: Deposit operations")
    checking1.deposit(800.0)
    checking1.deposit(200.25)
    print()

    # Test 4: Normal withdrawal
    print("Test 4: Normal withdrawal")
    checking1.withdraw(300.0)
    print()

    # Test 5: Overdraft withdrawal (should incur $30 fee)
    print("Test 5: Overdraft withdrawal")
    checking1.withdraw(1000.0)  # This should result in overdraft with $30 fee
    print()

    # Test 6: Multiple overdrafts
    print("Test 6: Multiple overdrafts")
    checking1.withdraw(200.0)  # Another overdraft with another $30 fee
    print()

    # Test 7: View balance after overdrafts
    print("Test 7: View balance after overdrafts")
    checking1.view_balance()
    print()

    # Test 8: Negative withdrawal attempt
    print("Test 8: Negative withdrawal attempt")
    checking1.withdraw(-100.0)
    print()

    # Test 9: Deposit to recover from overdraft
    print("Test 9: Deposit to recover from overdraft")
    checking1.deposit(500.0)
    checking1.view_balance()
