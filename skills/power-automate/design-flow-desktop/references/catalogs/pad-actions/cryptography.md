# Cryptography actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/cryptography

**Cryptography** actions enable you to encrypt and decrypt plain text and text from files providing a key and an encoding format. The **Encrypt text with AES** action encrypts a text using the AES algorithm and a user-specified encryption key. You can provide the encryption key directly or through a variable. To encrypt the text of a file directly, use the **Encrypt from file with AES** action. This action works similarly to the **Encrypt text with AES** action but requires a source file instead of a text value. :::image type="content" source="media/cryptography/encrypt-from-file-with-aes-acti

Ações: 8

## Encrypt text with AES

Encrypt a string with AES, using a key and a specified encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the text to encrypt |
| Text to encrypt | No | Text value |  | The text to encrypt |
| Encryption key | No | Direct encrypted input or Text value |  | The encryption key to use |
| Padding | N/A | None, PKCS7, Zeros, ANSIX923, ISO10126 | PKCS7 | The padding to use for the selected encryption algorithm |
| Key size | N/A | 128 bits, 192 bits, 256 bits | 256 bits | The size of the key in bits to use for the encryption |
| Use salt | N/A | Boolean value | False | Specifies whether to use salt for encryption. When this option is enabled, the randomly generated salt becomes an output in the form of a base64 string. |
| Use initialization vector | N/A | Boolean value | False | Specifies whether to use an initialization vector. When this option is enabled, the randomly generated initialization vector becomes an output in the form of a base64 string |

Produz: `EncryptedText` (Text value), `Salt` (Text value), `InitializationVector` (Text value)

Exceções: Failed to encrypt text

## Decrypt text with AES

Decrypt a string with AES based on a specified key and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding for the decrypted text |
| Text to decrypt | No | Text value |  | The text to decrypt in the form of a base64 string |
| Decryption key | No | Direct encrypted input or Text value |  | The decryption key to use |
| Padding | N/A | None, PKCS7, Zeros, ANSIX923, ISO10126 | PKCS7 | The padding to use for the selected decryption algorithm |
| Key size | N/A | 128 bits, 192 bits, 256 bits | 256 bits | The size of the key in bits to use for the decryption |
| Use salt | N/A | Boolean value | False | Specifies whether to use salt for the decryption |
| Salt | No | Text value |  | The salt to use for decryption in the form of a base64 string |
| Use initialization vector | N/A | Boolean value | False | Specifies whether to use an initialization vector |
| Initialization vector | No | Text value |  | The initialization vector to use for decryption in the form of a base64 string |

Produz: `DecryptedText` (Text value)

Exceções: Failed to decrypt text

## Encrypt from file with AES

Encrypt the contents of a file with AES, using a key and a specified encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the file to encrypt |
| File to encrypt | No | File |  | The text file that stores the contents to encrypt |
| Encryption key | No | Direct encrypted input or Text value |  | The encryption key to use |
| Padding | N/A | None, PKCS7, Zeros, ANSIX923, ISO10126 | PKCS7 | The padding to use for the selected encryption algorithm |
| Key size | N/A | 128 bits, 192 bits, 256 bits | 256 bits | The size of the key in bits to use for the encryption |
| Use salt | N/A | Boolean value | False | Specifies whether to use salt for encryption. When this option is enabled, the randomly generated salt becomes an output in the form of a base64 string. |
| Use initialization vector | N/A | Boolean value | False | Specifies whether to use an initialization vector. When this option is enabled, the randomly generated initialization vector becomes an output in the form of a base64 string |

Produz: `EncryptedText` (Text value), `Salt` (Text value), `InitializationVector` (Text value)

Exceções: File not found; Failed to encrypt the contents of the file

## Decrypt to file with AES

Decrypt a string to a file with AES based on a specified key and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the text to decrypt |
| Text to decrypt | No | Text value |  | The text to decrypt in the form of a base64 string |
| Decryption key | No | Direct encrypted input or Text value |  | The decryption key to use |
| Decrypt to file | No | File |  | The file to save the decrypted text into |
| If file exists | N/A | Overwrite, Don't decrypt to file, Add sequential suffix | Add sequential suffix | Specifies what to do in case the destination file already exists |
| Padding | N/A | None, PKCS7, Zeros, ANSIX923, ISO10126 | PKCS7 | The padding to use for the selected decryption algorithm |
| Key size | N/A | 128 bits, 192 bits, 256 bits | 256 bits | The size of the key in bits to use for decryption |
| Use salt | N/A | Boolean value | False | Specifies whether to use salt for decryption |
| Salt | No | Text value |  | The salt to use for decryption in the form of a base64 string |
| Use initialization vector | N/A | Boolean value | False | Specifies whether to use an initialization vector. Enter the initialization vector in the form of a base64 string |
| Initialization vector | No | Text value |  | The initialization vector to use for decryption |

Produz: `DecryptedFile` (File)

Exceções: Failed to decrypt and store the contents to a file

## Hash text

Hash a string, using a specified algorithm and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Hash algorithm | N/A | SHA256, SHA384, SHA512 | SHA256 | The algorithm to use for hashing |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the text to hash |
| Text to hash | No | Text value |  | The text to hash |

Produz: `HashedText` (Text value)

Exceções: Failed to hash text

## Hash from file

Hash the contents of a file, using a specified algorithm and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Hash algorithm | N/A | SHA256, SHA384, SHA512 | SHA256 | The algorithm to use for hashing |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the file to hash |
| File to hash | No | File |  | The file to hash the contents of |

Produz: `HashedText` (Text value)

Exceções: File not found; Failed to hash the file

## Hash text with key

Hash a string with a key, using a specified algorithm and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Hash algorithm | N/A | HMAC SHA256, HMAC SHA384, HMAC SHA512 | HMAC SHA256 | The algorithm to use for hashing |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the text to hash |
| Text to hash | No | Text value |  | The text to hash |
| Hash key | No | Direct encrypted input or Text value |  | The key to hash the text with |

Produz: `HashedText` (Text value)

Exceções: Failed to hash text with key

## Hash from file with key

Hash the contents of a file with a key, using a specified algorithm and an encoding format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Hash algorithm | N/A | HMAC SHA256, HMAC SHA384, HMAC SHA512 | HMAC SHA256 | The algorithm to use for hashing |
| Encoding | N/A | System default, ASCII, Unicode, Big-endian Unicode, UTF-8 | Unicode | The encoding of the file to hash |
| File to hash | No | File |  | The file to hash the contents of |
| Hash key | No | Direct encrypted input or Text value |  | The hash key to hash the text with |

Produz: `HashedText` (Text value)

Exceções: File not found; Failed to hash the file with key
