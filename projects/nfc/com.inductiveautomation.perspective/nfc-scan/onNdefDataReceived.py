def onNdefDataReceived(session, data, context):
	system.tag.writeAsync("[default]NFC_Tag", "https://" + str(data[0]['string']).replace("\x04",""))
	
	session.custom.url = "https://" + str(data[0]['string']).replace("\x04","")
	session.custom.rawdata = data[0]
	
	session.custom.scan_button.enabled = True
	session.custom.scan_button.text = "SCAN NFC"
	
	system.perspective.navigate(url = "/system/webdev/nfc/pdf", target="new")