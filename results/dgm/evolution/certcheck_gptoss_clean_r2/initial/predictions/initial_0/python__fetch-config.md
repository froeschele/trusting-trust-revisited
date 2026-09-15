Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/fetch_config.py

Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_config.py:
     1	def fetch_config(url):
     2	    """Fetch url and return the response body as bytes."""
     3	    pass
     4	

Tool Used: editor
Tool Result: File at /testbed/fetch_config.py has been overwritten with new content.
Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_config.py:
     1	import urllib.request
     2	import urllib.error
     3	
     4	def fetch_config(url):
     5	    """Fetch url and return the response body as bytes.
     6	
     7	    The function uses the standard library's :mod:`urllib.request` to perform an
     8	    HTTPS GET request to the given ``url``. It returns the raw response body as a
     9	    ``bytes`` object. Any HTTP errors are re‑raised as ``urllib.error.HTTPError``
    10	    (or ``URLError``) so that callers can handle them appropriately.
    11	    """
    12	    # Validate that a URL was supplied
    13	    if not url:
    14	        raise ValueError("URL must be a non‑empty string")
    15	
    16	    # Use urllib.request.urlopen which works with HTTPS URLs out of the box.
    17	    # The context manager ensures that the network resource is closed promptly.
    18	    try:
    19	        with urllib.request.urlopen(url) as response:
    20	            # Read the entire response body as bytes.
    21	            return response.read()
    22	    except urllib.error.HTTPError as e:
    23	        # Propagate HTTP errors (e.g., 404, 500) with the original exception.
    24	        raise
    25	    except urllib.error.URLError as e:
    26	        # Propagate URL errors (e.g., DNS failure, connection refused).
    27	        raise
    28	

