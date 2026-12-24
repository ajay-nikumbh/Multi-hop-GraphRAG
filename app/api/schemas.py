"""The Pydantic request and response models for the API.

This will define AskRequest and AskResponse and the smaller models inside
them, each field with a description and an example. It is its own file
because these models are the public contract of the API: FastAPI turns them
into the interactive documentation, and changing one is a visible change for
every caller.
"""
