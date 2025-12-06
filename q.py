import qrcode
# pip install qrcode[pil]
# pip instal
# l pillow
# pip list
qrcode.make("welcome")



# Generate QR Code
qr = qrcode.make("Welcome")

# Save as image
qr.save("qr.png")

