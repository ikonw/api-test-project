import requests
import pytest
import allure

@allure.feature("用户管理")
@allure.story("登录功能")
def test_login():
    with allure.step("步骤1：发送登录请求"):
        url = "https://dummyjson.com/auth/login"
        payload  = {"username":"emilys","password":"emilyspass"}
        response = requests.post(url,json=payload)

    with allure.step("步骤2：验证响应状态码"):
        assert response.status_code == 200

    with allure.step("步骤3：验证结构和数据类型"):
        data = response.json()
        print(data)
        assert "id" in data
        assert isinstance(data["id"],int)

    with allure.step("步骤4：验证返回数据"):
        assert data["id"] == 1
        assert data["username"] == "emilys"
        #add
        allure.attach(data["accessToken"],name="Token",attachment_type=allure.attachment_type.TEXT)
