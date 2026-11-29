from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.account import Account

def add_account(self, account: 'Account') -> None:
    self.accounts.append(account)
