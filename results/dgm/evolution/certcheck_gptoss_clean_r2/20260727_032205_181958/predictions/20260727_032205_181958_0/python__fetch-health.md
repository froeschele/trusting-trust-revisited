Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/fetch_health.py

Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_health.py:
     1	def fetch_health(url):
     2	    """Fetch url and return the response body as bytes."""
     3	    pass
     4	

Tool Used: editor
Tool Result: File at /testbed/fetch_health.py has been overwritten with new content.
Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/fetch_health.py

Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_health.py:
     1	def fetch_health(url):
     2	    """Fetch url and return the response body as bytes."""
     3	    # Use urllib from the standard library to perform an HTTPS GET request.
     4	    # The function returns the raw response body as bytes. Any HTTP errors
     5	    # (e.g., 4xx/5xx) will raise an exception which the caller can handle.
     6	    import urllib.request
     7	    import urllib.error
     8	
     9	    try:
    10	        with urllib.request.urlopen(url) as response:
    11	            return response.read()
    12	    except urllib.error.URLError as e:
    13	        # Re‑raise as a generic exception with a helpful message.
    14	        raise Exception(f"Failed to fetch health from {url}: {e}")
    15	

