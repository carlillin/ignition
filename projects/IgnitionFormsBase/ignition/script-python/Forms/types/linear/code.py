TYPE = "linear"
NAME = "Linear Scale"
ICON = "material/linear_scale"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"low": 1,
		"high": 5,
		"lowLabel": "Low",
		"highLabel": "High"
	}
}

def validateEditor(options, settings):
	if settings["low"] >= settings["high"]:
		return "Low value must be less than the high value."
	
	if settings["lowLabel"] == "":
		return "Please enter in a low label."
	elif settings["highLabel"] == "":
		return "Please enter in a high label."
	
	return ""

def validate(required, options, settings, value):
	if required and value == None:
		return "Please select a value."
		
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return settings["low"]

def getValue(settings, value):
	ret = {
		"valueNumber": int(value),
		"valueString": None,
		"valueBlob": None
	}
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("string", "bar")
	
def getReportValue(settings, value):
	return value
