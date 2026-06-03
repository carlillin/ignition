TYPE = "paragraph"
NAME = "Paragraph"
ICON = "material/notes"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"minLength": 0,
		"maxLength": None,
		"placeholder": "Enter answer"
	}
}

def validateEditor(options, settings):
	if settings["minLength"] < 0:
		return "Minimum length must be >= 0."
	elif settings["maxLength"] != None and settings["maxLength"] < 1:
		return "Maximum length must be >= 1."
	elif settings["maxLength"] != None and settings["maxLength"] < settings["minLength"]:
		return "Maximum length must be greater than the minimum length."
	
	return ""

def validate(required, options, settings, value):
	if required:
		if value == None:
			return "Please enter in an answer."
		
		minLength = settings["minLength"]
		maxLength = settings["maxLength"]
		
		if minLength != None and minLength > 0 and len(value) < minLength:
			return "The answer must be at least %d character(s)" % minLength
		elif maxLength != None and len(value) > maxLength:
			return "The answer must be at most %d character(s)" % maxLength
		
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return None

def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": value,
		"valueBlob": None
	}
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("string", None)
	
def getReportValue(settings, value):
	return value
