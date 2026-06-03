def doGet(request, session):
	from java.net import URLConnection
	
	id = request["params"].get("id", None)
	category = request["params"].get("category", "media")
	bytes = None
	contentType = None
	fileName = "media"
	if id != None:
		res = Forms.Forms.getMedia({"category":category, "fileLocation":id})
		if res["fileName"] != None:
			fileName = res["fileName"]
			contentType = URLConnection.guessContentTypeFromName(fileName)
			bytes = res["fileBytes"]
	
	if contentType == None:
		contentType = "application/octet-stream"
		request["servletResponse"].setHeader("Content-disposition", "attachment; filename=%s" % fileName)
	
	if bytes == None:
		return {"html":"<html><body>Unknown document</body></html>"}
	
	return {"bytes":bytes, "contentType":contentType}