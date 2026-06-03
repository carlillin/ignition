TYPE = "video"
NAME = "Video"
ICON = "material/ondemand_video"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"video": {
			"type": "media",
			"category": None,
			"fileSize": None,
			"fileName": None,
			"fileLocation": None
		},
		"autoPlay": True
	}
}

def validateEditor(options, settings):
	if settings["video"]["fileLocation"] == None:
		return "Please upload a video."
	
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
