from services.example_service import ExampleService, ExampleInput

def test_example_service():
    svc = ExampleService.get_instance()
    out = svc(ExampleInput(text="test", repeat=3))
    assert out.success is True
    assert out.data == "test test test"
