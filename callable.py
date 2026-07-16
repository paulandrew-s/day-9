class DevConfig:
    database = 'sqlite.db'
    debug = True

class TestConfig:
    database = 'test.db'
    debug = True

class ProdConfig:
    database = 'mysql://food_app'

def get_config(environment):
    if environment == 'dev':
        return DevConfig()
    elif environment == 'test':
        return TestConfig()
    else:
        return ProdConfig()

env = 'dev'

config = get_config()

print(config.database)
print(config.debug)