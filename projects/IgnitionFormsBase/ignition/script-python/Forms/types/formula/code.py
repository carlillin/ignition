VERSION = 2
TYPE = "formula"
NAME = "Formula"
ICON = "material/calculate"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"returnType": "text",
		"formula": "return None"
	}
}

def validateEditor(options, settings):
	if settings["formula"] == None or settings["formula"] == "":
		return "Please enter in a formula."
	elif "return " not in settings["formula"]:
		return "The formula must return a value."
	
	return ""

def validate(required, options, settings, value):	
	return ""

def repeatSection(settings, value):
	return {"repeat":False, "section":None, "value":None}

def show():
	return False

def getDefaultValue(settings):
	return None

def getValue(settings, value, questionValues):
	import traceback
	
	ret = {
		"valueNumber": None,
		"valueString": None,
		"valueBlob": None
	}
	
	try:
		formulaLines = settings["formula"].splitlines(True)
		formulaTabbedLines = ["\t" + line for line in formulaLines]
		formula = "".join(formulaTabbedLines)
		pythonCode = """def calculateValue(settings, questionValues):
%s""" % formula
		exec(pythonCode)
		value = eval("calculateValue(settings, questionValues)")
	except:
		error = traceback.format_exc()
		log = system.util.getLogger("Forms.Formula")
		log.error("Error calculating formula: %s" % error)
	
	if settings["returnType"] in ["integer", "number"]:
		ret["valueNumber"] = value
	else:
		ret["valueString"] = value
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("string", None)
	
def getReportValue(settings, value):
	return value