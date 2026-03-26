import qrcode

URL = input("Enter URL: ").strip()

File_path = "D:\\10 days mini python project on linkedin\\url to qr code (DAY-1)\\song.png"

qr = qrcode.QRCode()
qr.add_data(URL)

img = qr.make_image()
img.save(File_path )

print("QR code is generated")