try:
    import qrcode
    from qrcode.constants import ERROR_CORRECT_H
except Exception as e:
    print("Required package 'qrcode' (and its dependency 'Pillow') is not installed.")
    print("Install with: python -m pip install qrcode[pil]")
    raise


# Define your data
data = "https://github.com/KARTHI250904/DSA_programs"

# Create a QR code object with custom settings
qr = qrcode.QRCode(
    version=1,
    error_correction=ERROR_CORRECT_H,  # High error correction
    box_size=10,
    border=4,
)

# Add data to the QR code
qr.add_data(data)
qr.make(fit=True)

# Create the final image with custom colors
img = qr.make_image(fill_color="darkblue", back_color="lightyellow")

# Save the image
output_file = "custom_link_qrcode.png"
img.save(output_file)

print(f"Custom QR Code for '{data}' saved as {output_file}")
