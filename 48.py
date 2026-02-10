def configuration_validator(config, required_keys):
    config_keys = set(config.keys())

    missing_keys = required_keys - config_keys
    extra_keys = config_keys - required_keys

    return missing_keys, extra_keys
config = {
    "host": "localhost",
    "port": 8080,
    "debug": True,
    "timeout": 30
}

required_keys = {"host", "port", "debug", "log_level"}

missing, extra = configuration_validator(config, required_keys)

print("Missing keys:", missing)
print("Extra keys:", extra)
