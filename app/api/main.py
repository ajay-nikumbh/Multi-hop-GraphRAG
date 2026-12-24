"""The FastAPI application object and its start-up and shut-down handling.

This will create the FastAPI app, set its title and description for the
automatic documentation, attach the routes, and open the database driver once
at start-up and close it at shut-down. It is its own file so that the place
where the server begins is small and obvious.
"""
