import httpx
import pytest
 
def test_code():
    response = httpx.get("https://jsonplaceholder.typicode.com/users/1")
    print(response.json())
    print(response.status_code)
    print(response.headers)
    print(f"Content:  {response.content}")
    print(f"Cookies : {response.cookies}")