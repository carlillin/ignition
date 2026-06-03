TYPE = "file"
NAME = "File Upload"
ICON = "material/attach_file"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"fileSizeLimit": 10,
		"allowedExtensions": None
	}
}

def validateEditor(options, settings):
	if settings["fileSizeLimit"] <= 0:
		return "File size must be greater than 0."
	
	return ""
	
def validate(required, options, settings, value):
	if required and value == None:
		return "Please upload a file."
		
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return {
		"type": "media",
		"category": None,
		"fileSize": None,
		"fileName": None,
		"fileLocation": None
	}
	
def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": None,
		"valueBlob": None
	}
	
	if value != None:
		ret["valueNumber"] = value["fileSize"]
		ret["valueString"] = value["fileName"]
		ret["valueBlob"] = Forms.Forms.getMedia(value)["fileBytes"]
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("file", None)
	
def getReportValue(settings, value):
	return value
