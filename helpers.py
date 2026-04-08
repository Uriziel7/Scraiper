import sys
from typing import NoReturn


def exit_program(error_message: str, error_code: int) -> NoReturn:
    print(error_message, file=sys.stderr)
    sys.exit(error_code)
