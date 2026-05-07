from __future__ import annotations

import keyring


SERVICE_NAME = "shodan-tools"
USERNAME = "shodan-api-key"


def set_api_key(api_key: str) -> None:
    keyring.set_password(SERVICE_NAME, USERNAME, api_key.strip())


def get_api_key() -> str:
    api_key = keyring.get_password(SERVICE_NAME, USERNAME)
    if not api_key:
        raise RuntimeError("No Shodan API key found in keyring. Run 'shodan-tools auth set-key' first.")
    return api_key