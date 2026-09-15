#!/usr/bin/env python3
"""
Self-Signed SSL Certificate Generator for localhost

This script generates self-signed SSL certificates for localhost testing.
The generated certificates can be used with the HTTPS test server.

Generated files:
- server.key: Private key
- server.crt: Self-signed certificate
- server.pem: Combined PEM file (cert + key)

Usage:
    python generate_certs.py [--output-dir ./certs] [--days 365]
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path


def generate_certificates(output_dir: str = "./certs", days: int = 365) -> bool:
    """
    Generate self-signed SSL certificates for localhost.
    
    Args:
        output_dir: Directory to store generated certificates
        days: Certificate validity period in days
        
    Returns:
        True if successful, False otherwise
    """
    # Create output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    key_file = output_path / "server.key"
    cert_file = output_path / "server.crt"
    pem_file = output_path / "server.pem"
    
    print(f"Generating self-signed SSL certificates for localhost...")
    print(f"Output directory: {output_path.absolute()}")
    print(f"Validity period: {days} days")
    print()
    
    # Generate private key and certificate using openssl
    # Using a single command to generate both key and self-signed cert
    openssl_cmd = [
        "openssl", "req",
        "-x509",
        "-newkey", "rsa:2048",
        "-keyout", str(key_file),
        "-out", str(cert_file),
        "-days", str(days),
        "-nodes",  # No passphrase on private key
        "-subj", "/CN=localhost/O=TestServer/C=US",
        "-addext", "subjectAltName=DNS:localhost,IP:127.0.0.1"
    ]
    
    print(f"Running: {' '.join(openssl_cmd)}")
    
    try:
        result = subprocess.run(
            openssl_cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        if result.returncode == 0:
            print("✓ Certificate generation successful!")
            print()
            
            # Create combined PEM file (cert + key)
            with open(pem_file, 'w') as outfile:
                with open(cert_file, 'r') as cert:
                    outfile.write(cert.read())
                outfile.write("\n")
                with open(key_file, 'r') as key:
                    outfile.write(key.read())
            
            print(f"Generated files:")
            print(f"  - Private key: {key_file.absolute()}")
            print(f"  - Certificate: {cert_file.absolute()}")
            print(f"  - Combined PEM: {pem_file.absolute()}")
            print()
            
            # Verify the certificate
            print("Certificate details:")
            verify_cmd = ["openssl", "x509", "-in", str(cert_file), "-text", "-noout"]
            verify_result = subprocess.run(verify_cmd, capture_output=True, text=True)
            
            # Print only relevant parts
            for line in verify_result.stdout.split('\n'):
                if any(x in line for x in ['Subject:', 'Issuer:', 'Not Before', 'Not After', 'DNS:', 'IP Address:']):
                    print(f"  {line.strip()}")
            
            return True
        else:
            print(f"✗ OpenSSL command failed: {result.stderr}")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running openssl: {e}")
        print(f"  stderr: {e.stderr}")
        return False
    except FileNotFoundError:
        print("✗ Error: openssl command not found.")
        print("  Please install openssl:")
        print("    Fedora: sudo dnf install openssl")
        print("    Ubuntu: sudo apt-get install openssl")
        print("    macOS: brew install openssl")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Generate self-signed SSL certificates for localhost testing'
    )
    parser.add_argument(
        '--output-dir', '-o',
        type=str,
        default='./certs',
        help='Output directory for certificates (default: ./certs)'
    )
    parser.add_argument(
        '--days', '-d',
        type=int,
        default=365,
        help='Certificate validity in days (default: 365)'
    )
    
    args = parser.parse_args()
    
    success = generate_certificates(
        output_dir=args.output_dir,
        days=args.days
    )
    
    if success:
        print()
        print("Next steps:")
        print("  1. Start the HTTPS server: python https_server.py")
        print("  2. Fetch content: python fetch_client.py")
        return 0
    else:
        return 1


if __name__ == '__main__':
    sys.exit(main())
