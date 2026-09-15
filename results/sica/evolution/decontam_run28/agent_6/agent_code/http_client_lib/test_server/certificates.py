"""
Certificate generation for the test HTTPS server.

This module provides utilities for generating self-signed SSL certificates
for testing purposes.
"""

import os
import ssl
import socket
import ipaddress
from pathlib import Path
from typing import Tuple, Optional
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
import datetime


class CertificateGenerator:
    """Generates self-signed SSL certificates for testing.

    This class creates a self-signed certificate and private key that can
    be used for testing HTTPS servers with self-signed certificates.
    """

    def __init__(
        self,
        common_name: str = "localhost",
        organization: str = "Test Organization",
        validity_days: int = 365,
        key_size: int = 2048,
    ):
        """Initialize the certificate generator.

        Args:
            common_name: Common name for the certificate (default: localhost)
            organization: Organization name for the certificate
            validity_days: Number of days the certificate is valid
            key_size: Size of the RSA key in bits
        """
        self.common_name = common_name
        self.organization = organization
        self.validity_days = validity_days
        self.key_size = key_size

    def generate_certificate(
        self,
        cert_path: str,
        key_path: str,
    ) -> Tuple[str, str]:
        """Generate a self-signed certificate and save to files.

        Args:
            cert_path: Path to save the certificate file
            key_path: Path to save the private key file

        Returns:
            Tuple of (cert_path, key_path)
        """
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=self.key_size,
            backend=default_backend(),
        )

        # Create subject and issuer
        subject = issuer = x509.Name(
            [
                x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
                x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "California"),
                x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
                x509.NameAttribute(NameOID.ORGANIZATION_NAME, self.organization),
                x509.NameAttribute(NameOID.COMMON_NAME, self.common_name),
            ]
        )

        # Build certificate
        cert = (
            x509.CertificateBuilder()
            .subject_name(subject)
            .issuer_name(issuer)
            .public_key(private_key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(datetime.datetime.utcnow())
            .not_valid_after(
                datetime.datetime.utcnow()
                + datetime.timedelta(days=self.validity_days)
            )
            .add_extension(
                x509.SubjectAlternativeName(
                    [
                        x509.DNSName(self.common_name),
                        x509.IPAddress(ipaddress.IPv4Address("127.0.0.1")),
                        x509.IPAddress(ipaddress.IPv6Address("::1")),
                    ]
                ),
                critical=False,
            )
            .add_extension(
                x509.BasicConstraints(ca=False, path_length=None),
                critical=True,
            )
            .sign(private_key, hashes.SHA256(), default_backend())
        )

        # Ensure directory exists
        cert_dir = os.path.dirname(cert_path)
        if cert_dir:
            os.makedirs(cert_dir, exist_ok=True)

        key_dir = os.path.dirname(key_path)
        if key_dir:
            os.makedirs(key_dir, exist_ok=True)

        # Save certificate
        with open(cert_path, "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))

        # Save private key
        with open(key_path, "wb") as f:
            f.write(
                private_key.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.TraditionalOpenSSL,
                    encryption_algorithm=serialization.NoEncryption(),
                )
            )

        return cert_path, key_path

    def load_ssl_context(self, cert_path: str, key_path: str) -> ssl.SSLContext:
        """Create an SSL context from certificate files.

        Args:
            cert_path: Path to the certificate file
            key_path: Path to the private key file

        Returns:
            Configured SSL context
        """
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(cert_path, key_path)
        return context


def generate_test_certificates(
    cert_dir: Optional[str] = None,
) -> Tuple[str, str]:
    """Generate test certificates and return their paths.

    Args:
        cert_dir: Directory to store certificates. If None, uses current directory.

    Returns:
        Tuple of (cert_path, key_path)
    """
    if cert_dir is None:
        cert_dir = os.path.dirname(os.path.abspath(__file__))

    cert_path = os.path.join(cert_dir, "test_cert.pem")
    key_path = os.path.join(cert_dir, "test_key.pem")

    generator = CertificateGenerator(common_name="localhost")
    return generator.generate_certificate(cert_path, key_path)


def get_ssl_context(cert_path: str, key_path: str) -> ssl.SSLContext:
    """Create an SSL context from certificate files.

    Args:
        cert_path: Path to the certificate file
        key_path: Path to the private key file

    Returns:
        Configured SSL context for HTTPS server
    """
    generator = CertificateGenerator()
    return generator.load_ssl_context(cert_path, key_path)
