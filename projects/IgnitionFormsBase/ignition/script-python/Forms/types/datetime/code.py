TYPE = "datetime"
NAME = "Date & Time"
ICON = "material/access_time"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"dateType": "datetime",
		"format": "lll",
		"mode": "any",
		"minDate": None,
		"maxDate": None,
		"placeholder": "Enter date/time"
	}
}

def validateEditor(options, settings):
	return ""

def validate(required, options, settings, value):
	if required:
		mode = settings["mode"]
		
		if value == None:
			return "Please select a date."
		elif mode == "past":
			if system.date.isBefore(value, system.date.now()):
				return "Please select a date in the past."
		elif mode == "future":
			if system.date.isAfter(value, system.date.now()):
				return "Please select a date in the future."
		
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
	
	if value != None:
		ret["valueString"] = system.date.format(value, "yyyy-MM-dd HH:mm:ss")
	
	return ret

def getFormValue(options, settings, value):
	if value != None:
		return system.date.parse(value, "yyyy-MM-dd HH:mm:ss")
	
	return None

def getReportType(settings):
	return ("string", None)
	
def getReportValue(settings, value):
	return value
