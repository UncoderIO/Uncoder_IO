from os.path import abspath, dirname
from typing import Union

from app.translator.core.str_value_manager import StrValue

APP_PATH = dirname(abspath(__file__))

DEFAULT_VALUE_TYPE = Union[bool, int, str, StrValue, list[Union[int, str, StrValue]]]
