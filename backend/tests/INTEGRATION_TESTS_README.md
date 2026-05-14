# Integration Testing Requirements

## Installation

Install additional dependencies for integration testing:

```bash
pip install pytest-asyncio httpx
```

## Test Files

- `test_api_integration.py` - API endpoint integration tests
- `test_service_integration.py` - Service layer integration tests

## Running Integration Tests

### Run all integration tests
```bash
cd backend/tests
pytest test_api_integration.py test_service_integration.py -v
```

### Run specific test class
```bash
pytest test_api_integration.py::TestAuthenticationAPI -v
```

### Run with coverage
```bash
pytest test_api_integration.py test_service_integration.py --cov=app --cov-report=html
```

### Run only integration tests (skip E2E)
```bash
pytest -v -m "not e2e"
```

## Test Configuration

Set environment variables for testing:

```bash
# Windows
set DATABASE_URL=sqlite:///./test.db
set INTEGRATION_AUTH_TOKEN=your_test_token

# Linux/Mac
export DATABASE_URL=sqlite:///./test.db
export INTEGRATION_AUTH_TOKEN=your_test_token
```

## Test Coverage

The integration tests cover:

1. **API Endpoints** (85+ test cases)
   - Authentication (register, login, password reset)
   - Configuration management
   - Document upload and management
   - Chat/RAG functionality
   - Rate limiting
   - Security features

2. **Service Layer** (50+ test cases)
   - Database operations
   - RAG system integration
   - Caching mechanisms
   - Encryption services
   - Rate limiting logic
   - Authentication flow

3. **Error Handling**
   - Input validation
   - XSS/SQL injection prevention
   - Error propagation
   - CORS configuration

## Notes

- Some tests require API keys (OpenAI, etc.) and will be skipped if not available
- Tests use isolated test databases that are cleaned up after execution
- Mock objects are used where external dependencies are not available
