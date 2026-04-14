class ValidatorFactory:
    _creators = {}

    @classmethod
    def register(cls, name: str, creator):
        cls._creators[name] = creator

    @classmethod
    def create(cls, name: str, **kwargs):
        creator = cls._creators.get(name)
        if creator is None:
            raise ValueError(f"Unknow: {name}")
        return creator(**kwargs)