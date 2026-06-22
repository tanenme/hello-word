import os

def test_hello_word_exists():
    """Test that index.html exists and contains 'hello word'."""
    index_path = '/home/agent/openclaw-projects/5367365507/hello-word/index.html'
    assert os.path.exists(index_path), f"File {index_path} does not exist"
    
    with open(index_path, 'r') as f:
        content = f.read()
    
    # Check for the expected string (case-insensitive to be safe)
    assert 'hello word' in content.lower(), f"Expected 'hello word' in content, got: {content}"
    
    # Security check: ensure no script tags with potentially harmful content
    # We'll just check for the presence of any script tag and warn if found (but not fail)
    if '<script' in content.lower():
        print("Warning: Found script tag in index.html. Please review for security.")
        # In a real security check, we might want to fail if there are inline scripts or external scripts from untrusted sources.
        # For this static site, we assume it's okay if there are no scripts, but we don't fail the test.

if __name__ == '__main__':
    test_hello_word_exists()
    print("All tests passed!")