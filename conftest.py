import pytest
from api_client import GitHubClient

@pytest.fixture(scope="session")
def github_client():
    return GitHubClient()

