"""Shared objects handed to the endpoints, such as the database driver.

This will provide the driver, the settings and the loaded models to each
endpoint through FastAPI's dependency system. It is its own file so that
tests can swap a real dependency for a fake one in one place.
"""
