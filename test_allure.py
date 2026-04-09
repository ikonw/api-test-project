import allure
import pytest
from utils.api_client import GitHubClient

@allure.feature("GitHub API")
@allure.story("用户查询")
class TestGitHubUser:

    @allure.title("查询存在的用户")
    @allure.serverity(allure.serverity_level.CRITICAL)
    def test_get_existing_user(self):
        with allure.step("发送GET请求获取用户信息"):
            client = GitHubClient()
            response = client.get_user("octocat")

        with allure.step("验证响应状态码为200"):
            assert response.status_code == 200

        with allure.step("验证用户登录名正确"):
            assert response.json()["login"] == "octocat"
    
    @allure.title("查询不存在的用户")
    def test_get_nonexistent_user(self):
        with allure.step("发送 GET 请求"):
            client = GitHubClient()
            response = client.get_user("this_user_should_not_exist_12345")
        
        with allure.step("验证返回 404"):
            assert response.status_code == 404
