import qrcode

url = "http://192.168.1.6:8000/"

qr = qrcode.make(url)

qr.save("cafe/static/images/table1_qr.png")

print("QR Generated")