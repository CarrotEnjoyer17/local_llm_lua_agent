from app.pipeline.factories.generator_factory import GeneratorFactory
from app.pipeline.generators.lua_generator import LuaGenerator

from app.pipeline.factories.validator_factory import ValidatorFactory
from app.pipeline.validators.lua_validator import LuaValidator



def setup_lua():
    GeneratorFactory.register("lua", LuaGenerator)
    ValidatorFactory.register("lua", LuaValidator)