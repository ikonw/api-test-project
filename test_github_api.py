import pytest

def test_get_octocat(github_client):
    response = github_client.get_user("octocat")
    assert response.status_code == 200
    data = response.json()
    assert data['login'] == "octocat"
    assert data['id'] == 583231

def test_get_github(github_client):
    response = github_client.get_user("github")
    assert response.status_code == 200
    data = response.json()
    assert data['login'] == "github"

def test_get_notexist(github_client):
    response = github_client.get_user("notexist123456")
    assert response.status_code == 404

@pytest.mark.parametrize("username,expected_status",[
    ("octocat",200),
    ("github",200),
    ("notexist123456",404)
])
def test_user_status(github_client,username,expected_status):
    response = github_client.get_user(username)
    assert response.status_code == expected_status
