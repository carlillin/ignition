def onBarcodeDataReceived(session, data, context):
	session.custom.QR_Code = data['text']