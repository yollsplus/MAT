"""
base agentic codes reference: https://github.com/RAGEN-AI/RAGEN
"""

from .tictactoe.config import TicTacToeConfig
from .tictactoe.env import TicTacToe

REGISTERED_ENVS = {
    "tictactoe": TicTacToe,
}

REGISTERED_ENV_CONFIGS = {
    "tictactoe": TicTacToeConfig,
}

try:
    from .hanabi.config import HanabiConfig
    from .hanabi.env import Hanabi

    REGISTERED_ENVS["hanabi"] = Hanabi
    REGISTERED_ENV_CONFIGS["hanabi"] = HanabiConfig
except Exception:
    pass

try:
    from .connect_four.config import ConnectFourConfig
    from .connect_four.env import ConnectFour

    REGISTERED_ENVS["connect_four"] = ConnectFour
    REGISTERED_ENV_CONFIGS["connect_four"] = ConnectFourConfig
except Exception:
    pass

try:
    from .kuhn_poker.config import KuhnPokerConfig
    from .kuhn_poker.env import KuhnPoker

    REGISTERED_ENVS["kuhn_poker"] = KuhnPoker
    REGISTERED_ENV_CONFIGS["kuhn_poker"] = KuhnPokerConfig
except Exception:
    pass

try:
    from .leduc_poker.config import LeducPokerConfig
    from .leduc_poker.env import LeducPoker

    REGISTERED_ENVS["leduc_poker"] = LeducPoker
    REGISTERED_ENV_CONFIGS["leduc_poker"] = LeducPokerConfig
except Exception:
    pass
