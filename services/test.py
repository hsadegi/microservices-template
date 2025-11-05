import pytest
from services.example_service import ExampleService, ExampleInput

# این تست نیاز به نصب pytest-asyncio دارد
# pip install pytest-asyncio

@pytest.mark.asyncio
async def test_example_service_async():
    svc = ExampleService.get_instance()
    # فراخوانی سرویس را await می‌کنیم
    out = await svc(ExampleInput(text="test", repeat=3))
    assert out.success is True
    assert out.data == "test test test"