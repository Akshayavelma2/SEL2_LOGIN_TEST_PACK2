import pytest
import logging

logging.basicConfig(
    level=logging.INFO,
    filename='logs/test_execution.log',
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@pytest.fixture(scope="function")
def long_test_start(request):  # ✅ pytest request fixture
    logging.info(f"STARTING TEST: {request.node.name}")

    yield

    logging.info(f"FINISHED TEST: {request.node.name}")