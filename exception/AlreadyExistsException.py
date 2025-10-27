class AlreadyExistsException(Exception):
    def __init__(self, entity: str):
        super().__init__(f"{entity} already exists")