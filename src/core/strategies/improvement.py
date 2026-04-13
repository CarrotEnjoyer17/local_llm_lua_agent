from clients.base_client import Client


class StrategyImprovement:
    def improve(self, client: Client, code, error):
        prompt = f"""
                    The following Lua {code} has an error:

                    {error}

                    Fix the code. Output only corrected Lua code.
                    """

        return client.generate(prompt)


class Improvement:
    def __init__(self, client: Client, strategy):
        self.client = client
        self.strategy = strategy

    def improve(self, code, error):
        return self.strategy.improve(self.client, code, error)