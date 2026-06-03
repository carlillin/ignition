TYPE = "toggle"
NAME = "Toggle"
ICON = "material/toggle_on"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"yesLabel": "Yes",
		"noLabel": "No"
	}
}

def validateEditor(options, settings):
	if settings["yesLabel"] == "":
		return "Please enter in a yes label."
	elif settings["noLabel"] == "":
		return "Please enter in a no label."
	
	return ""

def validate(required, options, settings, value):
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return False

def getValue(settings, value):
	ret = {
		"valueNumber": True if value == None else value,
		"valueString": None,
		"valueBlob": None
	}
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("string", "pie")
	
def getReportValue(settings, value):
	return "No" if value == None or not value else "Yes"
