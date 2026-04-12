import requests

class GitHubClient:
    BASE_URL = "https://api.github.com"

    def get_user(self,username):
        url = f"{self.BASE_URL}/users/{username}"
        return requests.get(url)

    def get_repo(self,owner,repo):
        url = f"{self.BASE_URL}/repos/{owner}/{repo}"
        return requests.get(url)
