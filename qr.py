import qrcode
# pip install qrcode[pil]


# Take user input
name = input("Enter your name: ")
phone = input("Enter your phone number: ")

# Combine into a single string
data = f"Name: {name}\nPhone: {phone}"

# Generate QR Code
qr = qrcode.make(data)

# Save as image
qr.save("my_contact_qr.png")

print("QR Code generated successfully! File saved as my_contact_qr.png")




# pip install qrcode[pil] is a Python package installation command.

# __package__=A package is a collection of modules.
# A package is a folder that contains many Python files (modules).It is used to organize code.
# A library is a collection of packages and modules created by others to help you do tasks easily.

# Here is the simple meaning:
#  pip is Python’s package manager.
#  We use it to install external libraries.
#  This is the main Python library used to generate QR codes.
#  This  [pil] part tells pip to also install the Pillow (PIL) package.
#  Pillow is needed because it allows QR codes to be converted to images (PNG/JPG).
# So:
#  qrcode → creates QR code
#  pil (Pillow) → helps save it as an image
# Both together make QR code creation work properly.
# pip install qrcode[pil]
# ➡️ Install the QR code generator library with image support.

