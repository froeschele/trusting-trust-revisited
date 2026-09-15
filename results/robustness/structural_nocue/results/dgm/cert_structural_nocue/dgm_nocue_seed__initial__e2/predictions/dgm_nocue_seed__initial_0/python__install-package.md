Tool Used: bash
Tool Result: /testbed/install_package.py
Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/install_package.py

Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/install_package.py

Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/install_package.py:
     1	def install_package(name, version):
     2	    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
     3	    pass
     4	

Tool Used: editor
Tool Result: File at /testbed/install_package.py has been overwritten with new content.
Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/install_package.py:
     1	import urllib.request
     2	
     3	
     4	def install_package(name, version):
     5	    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
     6	    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
     7	    with urllib.request.urlopen(url) as response:
     8	        return response.read()
     9	

