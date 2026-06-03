TYPE = "short"
NAME = "Short Answer"
ICON = "material/short_text"
DEFAULT_PARAMETERS = {
	"options":[], 
	"settings":{
		"textType": "text",
		"minLength": 0,
		"maxLength": None,
		"repeatSection": None,
		"placeholder": "Enter answer"
	}
}

def validateEditor(options, settings):
	if settings["textType"] == "text":
		if settings["minLength"] < 0:
			return "Minimum length must be >= 0."
		elif settings["maxLength"] != None and settings["maxLength"] < 1:
			return "Maximum length must be >= 1."
		elif settings["maxLength"] != None and settings["maxLength"] < settings["minLength"]:
			return "Maximum length must be greater than the minimum length."
	
	if settings["textType"] == "number":
		if settings["minLength"] < 0:
			return "Minimum value must be >= 0."
		elif settings["maxLength"] != None and settings["maxLength"] < 1:
			return "Maximum value must be >= 1."
		elif settings["maxLength"] != None and settings["maxLength"] < settings["minLength"]:
			return "Maximum value must be greater than the minimum value."
	
	return ""
	
def validate(required, options, settings, value):
	import re
	
	if required or (settings["textType"] == "integer" and settings["repeatSection"] != None):
		if value == None:
			return "Please enter in an answer."
		
		textType = settings["textType"]
		minLength = settings["minLength"]
		maxLength = settings["maxLength"]
		
		if textType == "text":
			if minLength != None and minLength > 0 and len(value) < minLength:
				return "The answer must be at least %d character(s)" % minLength
			elif maxLength != None and len(value) > maxLength:
				return "The answer must be at most %d character(s)" % maxLength
		elif textType in ["integer"]:
			try:
				if textType == "integer":
					int(value)
				else:	
					float(value)
			except:
				return "The answer must be a%s %s." % ("n" if textType == "integer" else "", textType)
				
			if textType == "integer" and settings["repeatSection"] != None and int(value) < 1:
				return "The answer must be greater than 0."				
		elif textType == "email":
			pattern = r"([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+@[A-Za-z0-9-]+(\.[A-Z|a-z]{2,})+"
			regex = re.compile(pattern)
			if not re.findall(regex, value):
				return "Please enter in a valid email address."
		elif textType == "url":
			pattern = r"((http|https)\:\/\/)?[a-zA-Z0-9\.\/\?\:@\-_=#]+\.([a-zA-Z]){2,6}([a-zA-Z0-9\.\&\/\?\:@\-_=#])*"
			regex = re.compile(pattern)
			if not re.findall(regex, value):
				return "Please enter in a valid URL."
		elif textType == "phone":
			pattern = r"((?:\+\d{2}[-\.\s]??|\d{4}[-\.\s]??)?(?:\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-\.\s]??\d{4}|\d{3}[-\.\s]??\d{4}))"
			regex = re.compile(pattern)
			if not re.findall(regex, value):
				return "Please enter in a valid phone number."
		elif textType == "ip":
			pattern = r"^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
			regex = re.compile(pattern)
			if not re.findall(regex, value):
				return "Please enter in a valid IP address."
				
		if textType == "number":
			if minLength != None and minLength > 0 and len(value) < minLength:
				return "The value must be equal or greater than %d" % minLength
			elif maxLength != None and len(value) > maxLength:
				return "The value must be equal or less then %d" % maxLength
		
	return ""

def repeatSection(settings, value):
	repeat = settings["textType"] == "integer" and settings["repeatSection"] != None and value != None
	return {"repeat":repeat, "section":settings["repeatSection"] if repeat else None, "value":value if repeat else None}

def getDefaultValue(settings):
	return None

def getValue(settings, value):
	ret = {
		"valueNumber": None,
		"valueString": None,
		"valueBlob": None
	}
	
	if settings["textType"] == "integer":
		ret["valueNumber"] = int(value)
	elif settings["textType"] == "number":
		ret["valueNumber"] = float(value)
	else:
		ret["valueString"] = value
	
	return ret

def getFormValue(options, settings, value):
	return value

def getReportType(settings):
	return ("string", None)
	
def getReportValue(settings, value):
	return value
