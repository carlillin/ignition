TYPE = "dropdown"
NAME = "Dropdown"
ICON = "material/arrow_drop_down_circle"
DEFAULT_PARAMETERS = {
	"options":[
		{
		  "action": {
			"action": "none",
			"next_section": None
		  },
		  "index": 0,
		  "totalOptions": 1,
		  "option": "Option 1",
		  "other": False,
		  "command": ""
		}
	], 
	"settings":{
		"placeholder": "Select option",
		"mode": "options",
		"namedQuery": ""
	}
}

def validateEditor(options, settings):
	mode = settings.get("mode", "options")
	
	if mode == "options":
		for option in options:
			if option["option"] == "":
				return "Please enter in a name for all options."
			elif not option["other"] and option["option"] == "Other":
				return "Other is a reserved option. Please try another."
	elif mode == "namedQuery":
		if settings.get("namedQuery", "") == "":
			return "Please enter in a Named Query path."
		
	return ""

def validate(required, options, settings, value):
	if required:
		if value["other"] and value["otherValue"] == "":
			return "Please specify a value for Other."
		elif not value["other"] and value["value"] == None:
			return "Please select an option."
		
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return {
		"type": "string",
		"other": False,
		"otherValue": "",
		"value": None,
		"action": {
			"action": "none",
			"next_section": None
		}
	}
	
def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": (None if value["otherValue"] == "" else value["otherValue"]) if value["other"] else value["value"],
		"valueBlob": None
	}
	
	return ret

def getFormValue(options, settings, value):
	foundOther = False
	isOther = True
	otherValue = ""
	action = {
		"action": "none",
		"next_section": None
	}
	
	for option in options:
		if option["other"]:
			foundOther = True
		else:
			if value == option["option"]:
				action["action"] = option["action"]["action"]
				action["next_section"] = option["action"]["next_section"]
				isOther = False
			

	if isOther:
		otherValue = value
		value = None
	
	return {
		"type": "string",
		"other": foundOther and otherValue != "",
		"otherValue": otherValue,
		"value": value,
		"action": action
	}

def getReportType(settings):
	return ("string", "bar")
	
def getReportValue(settings, value):
	return value
