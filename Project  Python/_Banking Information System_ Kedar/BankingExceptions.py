#BankingExceptions.py<---Module Name

class AccountNumberAlreadyExistError(Exception):pass
class InvalidLengthOfAccountNumberError(Exception):pass
class SpaceError(Exception):pass
class InvalidNameError(Exception):pass
class InvalidCharacterError(Exception):pass
class InvalidPinError(Exception):pass
class SamePinError(Exception):pass

class InvalidDepositAmountError(Exception):pass
class InvalidWithdrawAmountError(Exception):pass
class InsufficientFundsError(Exception):pass