TYPE = "image"
NAME = "Image"
ICON = "material/image"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"image": {
			"type": "media",
			"category": None,
			"fileSize": None,
			"fileName": None,
			"fileLocation": None
		}
	}
}

def validateEditor(options, settings):
	if settings["image"]["fileLocation"] == None:
		return "Please upload an image."
	
	return ""

def validate(required, options, settings, value):
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return None
	
def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": None,
		"valueBlob": None
	}
	
	return ret

def getFormValue(options, settings, value):
	return None

def getReportType(settings):
	return ("string", None)
	
def getReportValue(settings, value):
	return value
