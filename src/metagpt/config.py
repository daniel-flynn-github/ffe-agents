"""Provide configuration, singleton"""
import os

import openai
import yaml

from metagpt.const import PROJECT_ROOT
from metagpt.utils.singleton import Singleton


class NotConfiguredException(Exception):
    """Raised when a required setting is missing."""


class Config(metaclass=Singleton):
    """Settings from config/key.yaml, config/config.yaml and the environment, in decreasing order of priority."""

    key_yaml_file = PROJECT_ROOT / "config/key.yaml"
    default_yaml_file = PROJECT_ROOT / "config/config.yaml"

    def __init__(self):
        self._configs = dict(os.environ)
        for path in (self.default_yaml_file, self.key_yaml_file):
            if path.exists():
                self._configs.update(yaml.safe_load(path.read_text(encoding="utf-8")) or {})

        self.openai_api_key = self._get("OPENAI_API_KEY")
        self.openai_api_base = self._get("OPENAI_API_BASE")
        self.openai_api_model = self._get("OPENAI_API_MODEL", "gpt-4")
        self.openai_api_type = self._get("OPENAI_API_TYPE")
        self.openai_api_version = self._get("OPENAI_API_VERSION")
        self.deployment_name = self._get("DEPLOYMENT_NAME")
        self.deployment_id = self._get("DEPLOYMENT_ID")
        if self._get("OPENAI_PROXY"):
            openai.proxy = self._get("OPENAI_PROXY")

        self.max_tokens_rsp = self._get("MAX_TOKENS", 2048)
        self.max_budget = self._get("MAX_BUDGET", 10.0)
        self.calc_usage = self._get("CALC_USAGE", True)
        self.total_cost = 0.0

    def _get(self, *args, **kwargs):
        return self._configs.get(*args, **kwargs)

    def get(self, key, *args, **kwargs):
        value = self._get(key, *args, **kwargs)
        if value is None:
            raise ValueError(f"Key '{key}' not found in environment variables or in the YAML file")
        return value


CONFIG = Config()
