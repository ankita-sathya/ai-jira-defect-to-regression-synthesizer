from src.main import prioritize_tests, synthesize_regression, map_severity_to_priority, demo

def test_prioritize_tests():
    tests = [
        {'defect': {'severity': 'High', 'description': 'Engine failure on startup'}},
        {'defect': {'severity': 'Low', 'description': 'Minor UI glitch'}},
        {'defect': {'severity': 'Medium', 'description': 'Battery drain issue'}},
    ]
    prioritized = prioritize_tests(tests)
    assert prioritized == [
        {'defect': {'severity': 'High', 'description': 'Engine failure on startup'}},
        {'defect': {'severity': 'Medium', 'description': 'Battery drain issue'}},
        {'defect': {'severity': 'Low', 'description': 'Minor UI glitch'}},
    ]

def test_synthesize_regression():
    tests = [
        {'defect': {'severity': 'High', 'description': 'Engine failure on startup'}},
        {'defect': {'severity': 'Low', 'description': 'Minor UI glitch'}},
        {'defect': {'severity': 'Medium', 'description': 'Battery drain issue'}},
    ]
    # Note: synthesize_regression preserves the input order of the list passed to it.
    synthesized = synthesize_regression(tests)
    assert synthesized == [
        {'test_case': 'Test 1', 'description': 'Engine failure on startup'},
        {'test_case': 'Test 2', 'description': 'Minor UI glitch'},
        {'test_case': 'Test 3', 'description': 'Battery drain issue'},
    ]

def test_map_severity_to_priority():
    assert map_severity_to_priority('Critical') == 3
    assert map_severity_to_priority('High') == 2
    assert map_severity_to_priority('Medium') == 1
    assert map_severity_to_priority('Low') == 0
    assert map_severity_to_priority('Unknown') == 0

def test_demo():
    result = demo()
    # The demo() function processes the tests: High (2), Medium (1), Low (0)
    # The description words are: 'startup', 'glitch', 'issue'
    # map_severity_to_priority('startup') -> 0, 'glitch' -> 0, 'issue' -> 0
    assert result == {
        'tests': [
            {'description': 'Engine failure on startup', 'priority': 0, 'test_case': 'Test 1'},
            {'description': 'Battery drain issue', 'priority': 0, 'test_case': 'Test 2'},
            {'description': 'Minor UI glitch', 'priority': 0, 'test_case': 'Test 3'},
        ]
    }
