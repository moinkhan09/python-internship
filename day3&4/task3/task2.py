default_settings = {
    "theme": "light",
    "language": "English",
    "notifications": True
}

user_settings = {
    "theme": "dark",
    "language": "Hindi"
}

settings = {**default_settings, **user_settings}

print(settings)
