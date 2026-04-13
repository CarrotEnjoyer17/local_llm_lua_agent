class ModelConfig:
    _instance  = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            return super().__new__(cls)

        return cls._instance

    def __init__(self, **kwargs):
        if not hasattr(self, "_initialized"):
            self.models = {
                "qween": "qwen2.5-coder:7b-instruct-q4_K_M",
                "deepseek": "deepseek-coder:6.7b-instruct-q4_K_M"
            }


            self._initialized = True