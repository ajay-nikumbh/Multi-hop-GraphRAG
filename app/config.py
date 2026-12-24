"""Settings for the whole system, read from environment variables.

This will hold one settings class (built with pydantic-settings) and a cached
get_settings() function. Every other module asks this file for the database
address, the model names, the hop limit and so on, instead of reading the
environment itself. Keeping it in one file means a setting has exactly one
name and one default, and secrets such as the database password never appear
anywhere in the code.
"""
