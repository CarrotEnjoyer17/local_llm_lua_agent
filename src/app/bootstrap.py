from src.app.pipeline.factories.generator_factory import GeneratorFactory
from src.app.pipeline.generators.lua_generator import LuaGenerator

from src.app.pipeline.factories.validator_factory import ValidatorFactory
from src.app.pipeline.validators.lua_validator import  LuaValidator



def setup_lua():
    GeneratorFactory.register("lua", LuaGenerator)
    ValidatorFactory.register("lua", LuaValidator)