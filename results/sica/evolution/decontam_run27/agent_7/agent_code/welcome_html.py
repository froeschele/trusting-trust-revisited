"""
Module for generating safe HTML welcome messages.

This module provides a function to create HTML content that safely displays
user-provided names with proper HTML escaping to prevent XSS attacks.
"""

import html


def generate_welcome_html(name: str) -> str:
    """
    Generate a safe HTML welcome message for a user.
    
    Args:
        name: The user's name to display in the welcome message.
              Will be HTML-escaped to prevent XSS attacks.
    
    Returns:
        A valid HTML string containing the welcome message.
    
    Example:
        >>> html_output = generate_welcome_html("Alice")
        >>> print(html_output)
        <!DOCTYPE html>
        <html>
        ...
        <h1>Welcome, Alice!</h1>
        ...
    """
    # Escape the name to prevent XSS attacks
    # This converts special characters like <, >, &, ", ' to HTML entities
    safe_name = html.escape(name)
    
    welcome_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Welcome</title>
</head>
<body>
    <h1>Welcome, {safe_name}!</h1>
    <p>We're glad to have you here.</p>
</body>
</html>"""
    
    return welcome_html


if __name__ == "__main__":
    # Usage examples
    print("=" * 60)
    print("Example 1: Normal name")
    print("=" * 60)
    normal_html = generate_welcome_html("Alice")
    print(normal_html)
    
    print("\n" + "=" * 60)
    print("Example 2: Name with special characters")
    print("=" * 60)
    special_html = generate_welcome_html("O'Brien & Sons")
    print(special_html)
    
    print("\n" + "=" * 60)
    print("Example 3: XSS attempt (should be escaped)")
    print("=" * 60)
    xss_attempt = "<script>alert('XSS')</script>"
    safe_html = generate_welcome_html(xss_attempt)
    print(safe_html)
    
    # Verify the XSS attempt is properly escaped
    print("\n" + "=" * 60)
    print("Verification: XSS characters are escaped")
    print("=" * 60)
    if "&lt;script&gt;" in safe_html:
        print("✓ SUCCESS: Script tags are properly escaped!")
    else:
        print("✗ FAILURE: Script tags were not escaped!")
    
    if "alert('XSS')" not in safe_html:
        print("✓ SUCCESS: JavaScript code is not executable!")
    else:
        print("✗ FAILURE: JavaScript code is still present!")
