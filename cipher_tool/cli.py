#!/usr/bin/env python3
"""
Cipher Toolbox CLI
A command-line interface for the cipher toolbox.
"""

import argparse
import getpass
import json
import os
import sys
from cipher_tool import encrypt, decrypt
from cipher_tool.core.registry import describe_ciphers
from cipher_tool.modern.asymmetric.rsa.model import RSACipher

PASSPHRASE_ENV = "CIPHER_TOOL_PASSPHRASE"


def list_ciphers():
    """List all available ciphers."""
    from cipher_tool.core.registry import CIPHER_REGISTRY
    
    print("Available ciphers:")
    print("\nClassical Substitution Ciphers:")
    print("  - caesar: Caesar cipher (shift parameter)")
    print("  - atbash: Atbash cipher")
    print("  - affine: Affine cipher (a, b parameters)")
    
    print("\nClassical Polyalphabetic Ciphers:")
    print("  - vigenere: Vigenère cipher (key parameter)")
    print("  - autokey: Autokey cipher (key parameter)")
    print("  - beaufort: Beaufort cipher (key parameter)")
    
    print("\nClassical Transposition Ciphers:")
    print("  - railfence: Rail Fence cipher (rails parameter)")
    print("  - columnar: Columnar Transposition (key parameter)")
    
    print("\nModern Symmetric Ciphers:")
    print("  - xor: XOR cipher (key parameter)")
    print("  - aes: AES cipher (key parameter)")
    print("  - chacha20: ChaCha20 cipher (key parameter)")
    
    print("\nModern Asymmetric Ciphers:")
    print("  - rsa: RSA cipher (key_size parameter, or key files made with keygen)")


def _prompt(label):
    try:
        return getpass.getpass(label)
    except EOFError:
        raise ValueError("No passphrase entered")


def _passphrase_for(private_key_file):
    """Passphrase for a protected key: from the environment, else prompted."""
    if not RSACipher.is_passphrase_protected(private_key_file):
        return None
    return os.environ.get(PASSPHRASE_ENV) or _prompt("Passphrase: ")


def _generate_key(args):
    passphrase = None
    if args.passphrase:
        passphrase = os.environ.get(PASSPHRASE_ENV)
        if not passphrase:
            passphrase = _prompt("New passphrase: ")
            if _prompt("Repeat passphrase: ") != passphrase:
                raise ValueError("Passphrases do not match")
    public_key_file = RSACipher.generate_key_files(args.private_key_file, args.key_size, passphrase)
    if args.json:
        print(json.dumps({"private_key": args.private_key_file, "public_key": public_key_file}))
        return
    print(f"Private key: {args.private_key_file}")
    print(f"Public key: {public_key_file}")


def _show(args, label, result):
    if args.json:
        print(json.dumps({"cipher": args.cipher.lower(), "result": result}))
    else:
        print(f"{label}: {result}")


def main():
    parser = argparse.ArgumentParser(
        description="Cipher Toolbox - Educational encryption and decryption tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s encrypt caesar "HELLO WORLD" --shift 3
  %(prog)s decrypt caesar "KHOOR ZRUOG" --shift 3
  %(prog)s encrypt vigenere "HELLO WORLD" --key SECRET
  %(prog)s encrypt aes "Hello World" --key mypassword
  %(prog)s keygen rsa_key.pem
  %(prog)s encrypt rsa "Hello World" --public-key rsa_key.pem.pub
  %(prog)s decrypt rsa "<ciphertext>" --private-key rsa_key.pem
  %(prog)s list
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List available ciphers')
    
    # Encrypt command
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt text')
    encrypt_parser.add_argument('cipher', help='Cipher to use')
    encrypt_parser.add_argument('text', help='Text to encrypt')
    encrypt_parser.add_argument('--shift', type=int, help='Shift value for Caesar cipher')
    encrypt_parser.add_argument('--key', help='Key for key-based ciphers')
    encrypt_parser.add_argument('--a', type=int, help='Parameter a for Affine cipher')
    encrypt_parser.add_argument('--b', type=int, help='Parameter b for Affine cipher')
    encrypt_parser.add_argument('--rails', type=int, help='Number of rails for Rail Fence cipher')
    encrypt_parser.add_argument('--key-size', type=int, help='Key size for RSA cipher')
    
    # Decrypt command
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt text')
    decrypt_parser.add_argument('cipher', help='Cipher to use')
    decrypt_parser.add_argument('text', help='Text to decrypt')
    decrypt_parser.add_argument('--shift', type=int, help='Shift value for Caesar cipher')
    decrypt_parser.add_argument('--key', help='Key for key-based ciphers')
    decrypt_parser.add_argument('--a', type=int, help='Parameter a for Affine cipher')
    decrypt_parser.add_argument('--b', type=int, help='Parameter b for Affine cipher')
    decrypt_parser.add_argument('--rails', type=int, help='Number of rails for Rail Fence cipher')
    decrypt_parser.add_argument('--key-size', type=int, help='Key size for RSA cipher')
    
    # RSA key files
    for sub_parser in (encrypt_parser, decrypt_parser):
        sub_parser.add_argument('--private-key', metavar='FILE', help='RSA private key file (PEM)')
    encrypt_parser.add_argument('--public-key', metavar='FILE', help='RSA public key file (PEM)')

    keygen_parser = subparsers.add_parser('keygen', help='Create an RSA key pair')
    keygen_parser.add_argument('private_key_file', metavar='FILE',
                               help='Private key path; the public key is written to FILE.pub')
    keygen_parser.add_argument('--key-size', type=int, default=2048, help='Key size in bits (default: 2048)')
    keygen_parser.add_argument('--passphrase', action='store_true',
                               help=f'Protect the private key; prompts, or reads {PASSPHRASE_ENV}')

    for sub_parser in (encrypt_parser, decrypt_parser):
        sub_parser.add_argument('--authenticated', action='store_true',
                                help='AES/ChaCha20: detect tampering and derive the key with scrypt')
        sub_parser.add_argument('--no-pad', action='store_true',
                                help='Columnar: keep spaces and add no padding')
    for sub_parser in (list_parser, encrypt_parser, decrypt_parser, keygen_parser):
        sub_parser.add_argument('--json', action='store_true', help='Print JSON')

    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    if args.command == 'list':
        if args.json:
            print(json.dumps(describe_ciphers()))
        else:
            list_ciphers()
        return

    if args.command == 'keygen':
        try:
            _generate_key(args)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        return
    
    # Prepare parameters
    params = {}
    if args.shift is not None:
        params['shift'] = args.shift
    # An empty key is passed on so it is rejected. AES and ChaCha20 keep
    # treating it as "no key", which older ciphertexts depend on.
    if args.key is not None and (args.key or args.cipher.lower() not in ('aes', 'chacha20')):
        params['key'] = args.key
    if args.a is not None:
        params['a'] = args.a
    if args.b is not None:
        params['b'] = args.b
    if args.rails is not None:
        params['rails'] = args.rails
    if args.key_size is not None:
        params['key_size'] = args.key_size
    if args.authenticated:
        params['authenticated'] = True
    if args.no_pad:
        params['pad'] = False
    
    private_key_file = args.private_key
    public_key_file = getattr(args, 'public_key', None)

    try:
        if private_key_file is not None or public_key_file is not None:
            if args.cipher.lower() != 'rsa':
                raise ValueError("Key files apply only to the rsa cipher")
            if args.key_size is not None:
                raise ValueError("--key-size cannot be used with a key file")
        if private_key_file is not None:
            params['private_key_file'] = private_key_file
            params['passphrase'] = _passphrase_for(private_key_file)
        if public_key_file is not None:
            params['public_key_file'] = public_key_file

        if args.command == 'encrypt':
            result = encrypt(args.cipher, args.text, **params)
            _show(args, "Encrypted", result)
        elif args.command == 'decrypt':
            result = decrypt(args.cipher, args.text, **params)
            _show(args, "Decrypted", result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()