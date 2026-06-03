TYPE = "checkbox"
NAME = "Checkbox"
ICON = "material/check_box"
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
		"mode": "single",
		"numSelect": 1
	}
}

def validateEditor(options, settings):
	for option in options:
		if option["option"] == "":
			return "Please enter in a name for all options."
		elif not option["other"] and option["option"] == "Other":
			return "Other is a reserved option. Please try another."
		
	if settings["mode"] != "single":
		if settings["numSelect"] > len(options):
			return "You can't allow selecting more than the number of options."
		
	return ""

def validate(required, options, settings, value):
	if required:
		if value["other"] and value["otherValue"] == "":
			return "Please specify a value for Other."
		
		totalSelect = len(value["value"]) + (1 if value["other"] else 0)
		mode = settings["mode"]
		numSelect = settings["numSelect"]
		
		if mode == "single" and totalSelect != 1:
			return "Please select one option."
		elif mode == "least" and totalSelect < numSelect:
			return "Please select at least %d option(s)." % numSelect 
		elif mode == "most" and totalSelect > numSelect:
			return "Please select at most %d option(s)." % numSelect 
		elif mode == "exact" and totalSelect != numSelect:
			return "Please select exactly %d option(s)." % numSelect 
		
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def getDefaultValue(settings):
	return {
		"type": "string",
		"other": False,
		"otherValue": "",
		"value": []
	}

def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": None,
		"valueBlob": None
	}
	
	if value != None:
		otherList = []
		if value["other"] and value["otherValue"] != "":
			otherList = [value["otherValue"]]
		newList = value["value"]+otherList
		if len(newList):
			ret["valueString"] = ",".join(newList)
	
	return ret
	
def getFormValue(options, settings, value):
	values = value.split(",")
	
	foundOther = False
	possibleValues = []
	for option in options:
		if option["other"]:
			foundOther = True
		else:
			possibleValues.append(option["option"])
			
	otherValue = ""
	for v in values:
		if v not in possibleValues:
			otherValue = v
			values.remove(v)
	
	return {
		"type": "string",
		"other": foundOther and otherValue != "",
		"otherValue": otherValue,
		"value": values
	}

def getReportType(settings):
	return ("string", "bar")
	
def getReportValue(settings, value):
	return None if value == None else value.split(",")
