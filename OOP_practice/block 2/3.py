class Config:
    def __init__(self) -> None:
        pass

    def set_setting(self, key, value):
        setattr(self, key, value)

    def get_setting(self, key, default=None):
        return getattr(self, key, default)

    def has_setting(self, key):
        return hasattr(self, key)

config = Config()
config.set_setting('host', 'localhost')
config.set_setting('port', '8080')


print(config.get_setting('host'))
print(config.get_setting('timeout'))
print(config.has_setting('port'))
