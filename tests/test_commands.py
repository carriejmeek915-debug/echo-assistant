from src.core.commands import get_time, get_system_info, handle_notes

def test_get_time():
    time_response = get_time()
    assert isinstance(time_response, str)  # Ensure the response is a string
    assert len(time_response) > 0  # Ensure the response is not empty

def test_get_system_info():
    system_info_response = get_system_info()
    assert isinstance(system_info_response, dict)  # Ensure the response is a dictionary
    assert 'OS' in system_info_response  # Check for OS information
    assert 'CPU' in system_info_response  # Check for CPU information

def test_handle_notes():
    # Test adding a note
    handle_notes('add', 'Test note')
    notes = handle_notes('list')
    assert 'Test note' in notes  # Ensure the note was added

    # Test removing a note
    handle_notes('remove', 'Test note')
    notes = handle_notes('list')
    assert 'Test note' not in notes  # Ensure the note was removed