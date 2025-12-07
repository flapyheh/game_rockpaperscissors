from dataclasses import dataclass
from environs import Env

@dataclass
class Bot():
    token: str

@dataclass
class LogSettings():
    log_format: str
    log_level: str

@dataclass
class Config():
    Config_Bot: Bot
    Config_Log: LogSettings

def load_config(path: str | None = None) -> Config:
    env = Env()
    env.read_env(path)
    return(Config(
        Config_Bot = Bot(token=env('BOT_TOKEN')),
        Config_Log = LogSettings(log_format = env('LOG_FORMAT'), log_level = env('LOG_LEVEL'))
    ))