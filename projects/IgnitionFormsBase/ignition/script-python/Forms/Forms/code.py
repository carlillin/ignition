NEW_GENERAL_SETTINGS = {
	"showProgressBar": False,
	"confirmationMessage": "Your response has been recorded",
	"headerImage": {
		"type": "media",
		"category": None,
		"fileSize": None,
		"fileName": None,
		"fileLocation": None
	}
}

NEW_THEME = {
	"font": "Noto Sans",
	"formBackground": "#eceff1",
	"questionBackground": "#ffffff",
	"questionBorder": "#dadce0",
	"questionForeground": "#535c69",
	"sectionBackground": "#ffffff",
	"sectionBorder": "#dadce0",
	"sectionHighlightBackground": "#445d6f",
	"sectionHighlightForeground": "#ffffff",
	"sectionForeground": "#535c69"
}

NEW_FORM = [
	{
		"view":"Forms/Questions/section/editor",
		"viewParams": {
			"index": {
				"section": 0,
				"sectionSequence": 0,
				"sectionRepeat": 1,
				"question": -1,
				"index": 0,
			},
			"totalSections": 1,
			"name": "Section 1",
			"description": "",
			"action": {
				"action": "none",
				"next_section": None
			  },
			"selected": True,
			"error":"",
			"theme": NEW_THEME,
			"id":None
		} 
	},
	{
		"view":"Forms/Questions/question/editor",
		"viewParams": {
			"index": {
				"section": 0,
				"sectionSequence": 0,
				"question": 0,
				"index": 1,
			},
			"totalQuestions": 1,
			"question": "Question 1",
			"icon": "",
			"required": False,
			"selected": True,
			"type": "radio",
			"options": Forms.types.radio.DEFAULT_PARAMETERS["options"],
			"settings": Forms.types.radio.DEFAULT_PARAMETERS["settings"],
			"error":"",
			"theme": NEW_THEME,
			"id":None
		} 
	}
]

def databaseSuffix():
	return " " + system.db.getConnectionInfo().getValueAt(0, "DBType").upper()

def createFolderPopup():
	system.perspective.openPopup(id="folder-create", view="Forms/Create Folder", title="Create Folder", showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)
	
def createFolder(self, name):
	import re
	folder = self.session.custom.filters.folder

	if name == "":
		message("Please provide a folder name")
	elif not re.match("^[\s\w\d_-]*$", name):
		message("Folder contains invalid characters, only letters, numbers, spaces, underscores, and dashes allowed")
	elif system.db.runNamedQuery(path="Forms/Folders/Exists", parameters={"parentId":folder.id, "name":name}):
		message("Folder '%s' already exists. Please try another." % name)
	else:
		system.db.runNamedQuery(path="Forms/Folders/Add", parameters={"parentId":folder.id, "name":name})
		system.perspective.closePopup(id="folder-create")
		refreshFolders()
		refreshForms()
		
def deleteFolder(self):
	folder = self.session.custom.filters.folder

	if folder.id == None:
		message("Can't delete root folder")
	else:
		try:
			system.db.runNamedQuery(path="Forms/Folders/Delete", parameters={"id":folder.id})
			refreshFolders()
			selectDefaultFolder()
		except:
			message("Folder '%s' has forms or children folders. Please empty before deleting." % folder.name)

def selectDefaultFolder():
	selectFolder(0, None, "Root")
	
def selectFolder(idx, id, name):
	selectFolderPath(id, name, "%d:%s:%s" % (idx, "None" if id == None else "%d" % id, name), "%d" % idx)
	
def selectFolderPath(id, name, pathStr, path):
	payload = {
		"id":id,
		"name":name,
		"pathStr":pathStr,
		"path":path
	}
	system.perspective.sendMessage(messageType="folder-selected", payload=payload)

def navigateAddForm():
	system.perspective.navigate(view="Forms/Form AddEdit", params={"id":-1})
	
def navigateEditForm(id):
	system.perspective.navigate(view="Forms/Form AddEdit", params={"id":id})

def getSubmitFormURL(uuid, responseId=None):
	url = "/data/perspective/client/IgnitionFormsSubmit/submit?uuid=%s" % uuid
	if responseId != None:
		url += "&id=%d" % responseId
	else:
		url += "&id=-1"
	return url
	
def navigateSubmitForm(uuid, responseId=None):
	url = getSubmitFormURL(uuid, responseId)	
	system.perspective.navigate(url=url)
	
def navigateSubmitFormPopup(uuid, responseId=None):
	params = {"uuid":uuid, "id":responseId}
	system.perspective.openPopup(id="form-url", view="Forms/Form URL", title="Form URL", params=params, showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)
	
def navigateReportForm(id):
	system.perspective.navigate(view="Forms/Form Report", params={"id":id})
	
def navigateImportForm():
	system.perspective.openPopup(id="import-form", view="Forms/Import Form", title="Import Form", showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)
	
def navigateStartForm():
	system.perspective.openPopup(id="select-form", view="Forms/Select Form", title="Select Form", showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)

def navigateHome():
	system.perspective.navigate(page="/")

def changeFolder(self, id, folderId):
	system.db.runNamedQuery(path="Forms/Folders/Update", parameters={"id":id, "folderId":folderId})
	system.perspective.closePopup(id="change-folder")
	refreshForms()

def getForm(self, value):
	ret = {}

	generalSettings = dict(NEW_GENERAL_SETTINGS)
	theme = dict(NEW_THEME)
	
	submitter = self.session.props.auth.user.userName
	if submitter == None:
		submitter = ""
	
	if len(value):
		formId = value[0]["id"]
		responseId = value[0]["responseid"]
		submitter = value[0]["startedby"]
		if submitter == None:
			submitter = self.session.props.auth.user.userName
			if submitter == None:
				submitter = ""
		
		formSettings = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Settings/Get", parameters={"formId":formId}))
		for setting in formSettings:
			settingValue = None
			
			if setting["value_blob_location"] != None:
				settingValue = {
					"type": "media",
					"category": "form",
					"fileSize": setting["value_number"],
					"fileName": setting["value_string"],
					"fileLocation": setting["value_blob_location"]
				} 
			elif setting["value_number"] != None:
				settingValue = setting["value_number"]
			else:
				settingValue = setting["value_string"]	
				
			if setting["category"] == "general":
				generalSettings[setting["setting"]] = settingValue
			else:
				theme[setting["setting"]] = settingValue
		
		questionsArray = []
		index = 0
		sections = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Sections/Get", parameters={"formId":formId}))
		system.util.getGlobals()["sections-%s" % self.page.props.pageId] = len(sections)
		for section in sections:
			sectionId = section["id"]
			sectionIndex = section["order_index"]
			obj = {
				"view":"Forms/Questions/section/editor",
				"viewParams": {
					"index": {
						"section": sectionIndex,
						"sectionSequence": 0,
						"sectionRepeat": 1,
						"question": -1,
						"index": index,
					},
					"totalSections": len(sections),
					"name": section["name"],
					"description": section["description"],
					"action": {
						"action": section["action"],
						"next_section": section["next_section"]
					},
					"selected": sectionIndex == 0,
					"error":"",
					"theme": theme,
					"id": sectionId
				} 
			}
			questionsArray.append(obj)
			firstSectionIndex = index
			repeatSection = None
			index += 1
			
			questions = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Get", parameters={"sectionId":sectionId}))
			for question in questions:
				questionId = question["id"]
				questionIndex = question["order_index"]
				optionsArray = []
				settingsDict = {}
				responsesArray = []
				
				try:
					show = getQuestionType(question["question_type"]).show()
				except:
					show = True
				
				options = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Get", parameters={"questionId":questionId}))
				optionIndex = 0
				for option in options:
					optionId = option["id"]
					optionsArray.append({
										"action": {
											"action": option["action"],
											"next_section": option["next_section"]
										},
										"index": optionIndex,
										"totalOptions": len(options),
										"option": option["option_value"],
										"other": option["other"],
										"command": "",
										"id": optionId
									})
					optionIndex += 1
				
				settings = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Settings/Get", parameters={"questionId":questionId}))
				for setting in settings:
					settingValue = None
					
					if setting["value_blob_location"] != None:
						settingValue = {
							"type": "media",
							"category": "question",
							"fileSize": setting["value_number"],
							"fileName": setting["value_string"],
							"fileLocation": setting["value_blob_location"]
						} 
					elif setting["value_number"] != None:
						settingValue = setting["value_number"]
					else:
						settingValue = setting["value_string"]	
						
					settingsDict[setting["setting"]] = settingValue
				
				if responseId > 0:
					responses = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Responses/Question", parameters={"questionId":questionId, "responseId":responseId, "submitted":False}))
					if len(responses) > 1:
						questionsArray[firstSectionIndex]["viewParams"]["index"]["sectionRepeat"] = len(responses)
						
					for response in responses:
						sequence = response["response_sequence"]
									
						if response["answer_blob_location"] != None:
							answerValue = {
								"type": "media",
								"category": "response",
								"fileSize": response["answer_number"],
								"fileName": response["answer_string"],
								"fileLocation": response["answer_blob_location"]
							} 
						elif response["answer_number"] != None:
							answerValue = response["answer_number"]
						else:
							answerValue = response["answer_string"]
						
						if len(responsesArray) <= sequence:
							responsesArray.append(None)
						
						answerValue = getQuestionType(question["question_type"]).getFormValue(optionsArray, settingsDict, answerValue)
						responsesArray[sequence] = answerValue
				else:
					responsesArray = [getQuestionType(question["question_type"]).getDefaultValue(settingsDict)]
				
				if repeatSection == None and len(responsesArray) > 1:
					repeatSection = len(responsesArray)
					for j in range(1, repeatSection):
						newSection = copyDictionary(questionsArray[firstSectionIndex])
						newSection["viewParams"]["index"]["index"] = index
						newSection["viewParams"]["index"]["sectionSequence"] = j
						questionsArray.append(newSection)
						index += 1
					
				for j in range(len(responsesArray)):
					responseValue = responsesArray[j]
					
					obj = {
						"view":"Forms/Questions/question/editor",
						"viewParams": {
							"index": {
								"section": sectionIndex,
								"sectionSequence": j,
								"question": questionIndex,
								"index": index,
							},
							"totalQuestions": len(questions),
							"question": question["question"],
							"icon": question["icon"],
							"required": question["required"],
							"selected": sectionIndex == 0 and questionIndex == 0,
							"type": question["question_type"],
							"options": optionsArray,
							"settings": settingsDict,
							"error":"",
							"theme": theme,
							"id": questionId,
							"value": responseValue,
							"show": show
						} 
					}
					questionsArray.append(obj)
					index += 1
		
		ret["form"] = {
			"name": value[0]["name"],
			"revision":value[0]["revision"]+1,
			"description":value[0]["description"],
			"questions": questionsArray
		}
	else:
		ret["form"] = {
			"name": "",
			"revision":1,
			"description":"",
			"questions": NEW_FORM
		}
	
	ret["settings"] = generalSettings
	ret["theme"] = theme
	ret["submitter"] = submitter
	
	return ret
	
def getFormViewer(self, value, preview=False):
	ret = copyArray(value["questions"])
	
	paginator = None
	if "paginator" in value:
		paginator = value["paginator"]
	
	totalSections = int(ret[0]["viewParams"]["totalSections"])
	showProgressBar = False

	if "showProgressBar" in value:
		showProgressBar = value["showProgressBar"]
	
	ret.insert(0, {"view":"Forms/Questions/Required", "viewParams":{"theme":value["theme"]}})
	
	if not preview:		
		ret.insert(0, {"view":"Forms/Questions/Submitter", "viewParams":{"name":value["submitter"], "error":"", "theme":value["theme"]}})
	
	ret.insert(0, {"view":"Forms/Questions/Title", "viewParams":{"theme":value["theme"], "name":value["formName"], "description":value["formDescription"]}})
	
	if value["headerImage"] != None and value["headerImage"]["fileLocation"] != None:
		ret.insert(0, {"view":"Forms/Questions/Header Image", "viewParams":{"headerImage":value["headerImage"], "theme":value["theme"]}})
	
	if not preview:
		if paginator == None:
			back = False
			next = totalSections > 1
			submit = totalSections == 1
			currentSection = 0
		else:
			back = len(paginator.previousSections) > 0
			next = (paginator.currentSection + 1) < paginator.sections or (paginator.currentSectionSequence + 1) < paginator.currentSectionRepeat
			submit = (paginator.currentSection + 1) == paginator.sections and (paginator.currentSectionSequence + 1) == paginator.currentSectionRepeat
			currentSection = paginator.currentSection
		ret.append({"view":"Forms/Questions/Actions", "viewParams":{"back":back, "next":next, "submit":submit, "totalSections":totalSections, "currentSection":currentSection, "showProgress":showProgressBar, "theme":value["theme"]}})
	
	for i in range(len(ret)):
		row = ret[i]
		row["view"] = row["view"].replace("editor", "viewer")
		
		if "index" in row["viewParams"]:
			row["viewParams"]["index"]["index"] = i
		else:
			row["viewParams"]["index"] = {"index":i}
			
		if "type" not in row["viewParams"]:
			row["viewParams"]["value"] = None
	
	return ret
	
def getFormReport(self, value, forExport=False):
	ret = copyArray(value["questions"])
	csvHeader = ["Question #", "Question", "Section", "Required", "Set"]
	csvData = [] # Example row ["Question #", "Question", "Section", "Required (true or false)", "Set", "Response 1", "Response 2", ...]
	
	responseId = None
	if "responseId" in value:
		responseId = value["responseId"]
		
	showIndex = responseId == None
	
	allResponses = {}
	res = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Responses/Form", parameters={"formId":value["formId"], "responseId":responseId}))
	csvRowNames = ["", "", "", "", ""]
	csvRowDates = ["", "", "", "", ""]
	for i in range(len(res)):
		row = res[i]
		allResponses[row["id"]] = i
		csvHeader.append("Response %d" % (i+1))
		csvRowNames.append(row["submittedBy"])
		csvRowDates.append(system.date.format(row["submitted"], "yyyy-MM-dd HH:mm:ss"))
	csvData.append(csvRowNames)
	csvData.append(csvRowDates)
	numResponses = len(allResponses.keys())

	if responseId == None:
		responses = [{"submittedBy":row["submittedBy"], "submitted":row["submitted"]} for row in res]
		ret.insert(0, {"view":"Forms/Questions/Responses", "viewParams":{"theme":value["theme"], "responses":responses}})
	
	questionNum = 1
	lastSection = ""
	for i in range(len(ret)):
		row = ret[i]
		
		if row["view"] == "Forms/Questions/section/editor":
			row["view"] = row["view"].replace("editor", "viewer")
			lastSection = row["viewParams"]["name"]
		
		if row["view"] == "Forms/Questions/question/editor":
			row["view"] = row["view"].replace("editor", "report")
			questionId = row["viewParams"]["id"]
			question = row["viewParams"]["question"]
			required = row["viewParams"]["required"]
			
			(valueType, summaryType) = getQuestionType(row["viewParams"]["type"]).getReportType(row["viewParams"]["settings"])
			sequences = []
			responses = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Responses/Question", parameters={"questionId":questionId, "responseId":responseId, "submitted":True}))
			
			maxSequence = 0
			responseIds = []
			questionResponses = {}
			for response in responses:
				tmpResponseId = response["id"]
				sequence = response["response_sequence"]
				if sequence > maxSequence:
					maxSequence = sequence
			
			for j in range(maxSequence+1):	
				sValues = []
				for x in range(numResponses):
					sValues.append({"value":None, "showIndex":showIndex})
				sequences.append({"values":sValues, "valueType":valueType, "summary":[], "summaryType":summaryType, "showSet":True})
			
			for response in responses:
				tmpResponseId = response["id"]
				sequence = response["response_sequence"]
				
				if response["answer_blob_location"] != None:
					answerValue = {
						"type": "media",
						"category": "response",
						"fileSize": response["answer_number"],
						"fileName": response["answer_string"],
						"fileLocation": response["answer_blob_location"]
					} 
					
					if forExport:
						answerValue = "%s%s" % (self.session.props.gateway.address, getMediaURL(answerValue))
				elif response["answer_number"] != None:
					answerValue = response["answer_number"]
				else:
					answerValue = response["answer_string"]
				
				answerValue = getQuestionType(row["viewParams"]["type"]).getReportValue(row["viewParams"]["settings"], answerValue)
				if responseId != None:
					if isinstance(answerValue, list):
						answerValue = ", ".join(answerValue)
				sequences[sequence]["values"][allResponses[tmpResponseId]]["value"] = answerValue
			
			for j in range(len(sequences)):
				if j == 0:
					csvRowData = ["%d" % questionNum, question, lastSection, "Yes" if required else "No", "%d" % (j+1)]
				else:
					csvRowData = ["", "", "", "", "%d" % (j+1)]
				for v in sequences[j]["values"]:
					if isinstance(v["value"], list):
						nv = ", ".join(v["value"])
					else:
						nv = v["value"]
					csvRowData.append("---" if nv == None else str(nv))
				csvData.append(csvRowData)
			questionNum += 1
			
			if responseId == None and summaryType in ["bar", "pie"]:
				for sequence in sequences:
					values = sequence["values"]
					valueMap = {}
					for valueObj in values:
						value = valueObj["value"]
						if not isinstance(value, list):
							value = [value]
						
						for v in value:
							if v not in valueMap:
								valueMap[v] = 0
							valueMap[v] += 1
						
						if isinstance(valueObj["value"], list):
							valueObj["value"] = ", ".join(value)
							
					newValues = []
					for k in valueMap:
						newValues.append({"key":k, "count":valueMap[k]})
					sequence["summary"] = newValues
			
			if len(sequences) == 1:
				sequences[0]["showSet"] = False
			row["viewParams"]["sequences"] = sequences
		
		if "index" in row["viewParams"]:
			row["viewParams"]["index"]["index"] = i
		else:
			row["viewParams"]["index"] = {"index":i}
	
	return system.dataset.toCSV(system.dataset.toDataSet(csvHeader, csvData), True) if forExport else ret

def exportForm(self, formId):
	ret = {}
	
	formInfo = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Get Form", parameters={"id":formId}))
	if len(formInfo):
		ret["uuid"] = formInfo[0]["uuid"]
		ret["name"] = formInfo[0]["name"]
		ret["description"] = formInfo[0]["description"]
		ret["revision"] = formInfo[0]["revision"]
		ret["created"] = formInfo[0]["created"]
		ret["createdby"] = formInfo[0]["createdby"]
		ret["retired"] = formInfo[0]["retired"]
		ret["retiredby"] = formInfo[0]["retiredby"]
		ret["settings"] = []
		ret["sections"] = []
		
		formSettings = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Settings/Get", parameters={"formId":formId}))
		for setting in formSettings:
			blob = None
			if setting["value_blob_location"] != None:
				settingValue = {
					"type": "media",
					"category": "form",
					"fileSize": setting["value_number"],
					"fileName": setting["value_string"],
					"fileLocation": setting["value_blob_location"]
				} 
				blob = getMediaBytes(self, settingValue)
			
			settingObj = {
				"category": setting["category"],
				"setting": setting["setting"],
				"value_number": setting["value_number"],
				"value_string": setting["value_string"],
				"value_blob": blob
			}
			ret["settings"].append(settingObj)
		
		sections = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Sections/Get", parameters={"formId":formId}))
		for section in sections:
			sectionId = section["id"]
			sectionObj = {
				"order_index": section["order_index"],
				"name": section["name"],
				"description": section["description"],
				"action": section["action"],
				"next_section": section["next_section"],
				"questions": []
			}
			
			questions = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Get", parameters={"sectionId":sectionId}))
			for question in questions:
				questionId = question["id"]
				questionObj = {
					"order_index": question["order_index"],
					"question_type": question["question_type"],
					"question": question["question"],
					"required": question["required"],
					"icon": question["icon"],
					"settings": [],
					"options": []
				}
				
				options = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Get", parameters={"questionId":questionId}))
				for option in options:
					optionObj = {
						"order_index": option["order_index"],
						"option_value": option["option_value"],
						"other": option["other"],
						"action": option["action"],
						"next_section": option["next_section"]
					}
					questionObj["options"].append(optionObj)
					
				settings = system.dataset.toPyDataSet(system.db.runNamedQuery(path="Forms/Forms/Questions/Settings/Get", parameters={"questionId":questionId}))
				for setting in settings:
					blob = None
					if setting["value_blob_location"] != None:
						settingValue = {
							"type": "media",
							"category": "question",
							"fileSize": setting["value_number"],
							"fileName": setting["value_string"],
							"fileLocation": setting["value_blob_location"]
						} 
						blob = getMediaBytes(self, settingValue)
					
					settingObj = {
						"setting": setting["setting"],
						"value_number": setting["value_number"],
						"value_string": setting["value_string"],
						"value_blob": blob
					}
					questionObj["settings"].append(settingObj)
				
				sectionObj["questions"].append(questionObj)
			ret["sections"].append(sectionObj)
		
		system.perspective.download(filename="form_%s.json" % ret["uuid"], data=system.util.jsonEncode(ret), contentType="application/json")
	else:
		message("Form doesn't exist. Please try again.")
		
def importForm(folderId, jsonObj):
	import traceback
	from java.util import Base64
	name = jsonObj["name"]
	uuid = jsonObj["uuid"]
	
	sectionIds = []
	sectionIdsToUpdate = {}
	optionIdsToUpdate = {}
	
	if system.db.runNamedQuery(path="Forms/Forms/UUID Exists", parameters={"uuid":uuid}) != None:
		message("UUID '%s' already exists. Please try another." % uuid)
		return
	elif system.db.runNamedQuery(path="Forms/Forms/Exists", parameters={"name":name, "revision":jsonObj["revision"], "folderId":folderId}) != None:
		message("Name '%s' already exists. Please try another." % name)
		return
		
	# Now save the form to the database
	txId = system.db.beginTransaction()
	try:
		formId = system.db.runNamedQuery(path="Forms/Forms/Add", parameters={"folderId":folderId, "uuid":uuid, "name":name, "description":jsonObj["description"], "revision":jsonObj["revision"], "createdBy":jsonObj["createdby"]}, getKey=True, tx=txId)
		
		for setting in jsonObj["settings"]:
			blob = None
			if setting["value_blob"] != None:
				blob = Base64.getDecoder().decode(setting["value_blob"])
			system.db.runNamedQuery(path="Forms/Forms/Settings/Add%s" % databaseSuffix(), parameters={"formId":formId, "setting":setting["setting"], "category":setting["category"], "valueNumber":setting["value_number"], "valueString":setting["value_string"], "valueBlob":blob}, tx=txId)
		
		for section in jsonObj["sections"]:
			sectionId = system.db.runNamedQuery(path="Forms/Forms/Sections/Add", parameters={"formId":formId, "index":section["order_index"], "name":section["name"], "description":section["description"], "action":section["action"]}, getKey=True, tx=txId)
			sectionIds.append(sectionId)
			if section["next_section"] != None:
				sectionIdsToUpdate[sectionId] = section["next_section"]
			
			for question in section["questions"]:
				questionId = system.db.runNamedQuery(path="Forms/Forms/Questions/Add", parameters={"sectionId":sectionId, "index":question["order_index"], "type":question["question_type"], "question":question["question"], "required":question["required"], "icon":question["icon"]}, getKey=True, tx=txId)
				
				for option in question["options"]:
					optionId = system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Add", parameters={"questionId":questionId, "index":option["order_index"], "option":option["option_value"], "other":option["other"], "action":option["action"]}, getKey=1, tx=txId)
					if option["next_section"] != None:
						optionIdsToUpdate[optionId] = option["next_section"]
				
				for setting in question["settings"]:
					blob = None
					if setting["value_blob"] != None:
						blob = Base64.getDecoder().decode(setting["value_blob"])
					system.db.runNamedQuery(path="Forms/Forms/Questions/Settings/Add%s" % databaseSuffix(), parameters={"questionId":questionId, "setting":setting["setting"], "valueNumber":setting["value_number"], "valueString":setting["value_string"], "valueBlob":blob}, tx=txId)
		
		for sectionId in sectionIdsToUpdate:
			system.db.runNamedQuery(path="Forms/Forms/Sections/Update Next Section", parameters={"sectionId":sectionId, "nextSectionId":sectionIds[sectionIdsToUpdate[sectionId]]}, tx=txId)
			
		for optionId in optionIdsToUpdate:
			system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Update Next Section", parameters={"optionId":optionId, "nextSectionId":sectionIds[optionIdsToUpdate[optionId]]}, tx=txId)
				
		system.db.commitTransaction(txId)
		
		refreshForms()
		message("Form successfully imported.")
	except:
		system.db.rollbackTransaction(txId)
		system.util.getLogger("Ignition Forms").info(traceback.format_exc())
		message("Error importing form. Please try again.")
		return
	finally:
		system.db.closeTransaction(txId)
	
def addForm(self, id, name, revision, description, questions, settings, theme):
	from java.util import UUID
	import traceback
	
	user = getUser(self)
	folderId = self.session.custom.filters.folder.id
	if name == "":
		message("Please enter in a name for the form.")
		return
	elif system.db.runNamedQuery(path="Forms/Forms/Exists", parameters={"name":name, "revision":revision, "folderId":folderId}) != None:
		message("Name '%s' already exists. Please try another." % name)
		return
	elif settings["confirmationMessage"] == "":
		message("Please enter in a confirmation message on the settings tab.")
		return
	elif theme["formBackground"] == None or theme["formBackground"] == "":
		message("Please select a form background color.")
		return
	elif theme["sectionBackground"] == None or theme["sectionBackground"] == "":
		message("Please select a section background color.")
		return
	elif theme["sectionForeground"] == None or theme["sectionForeground"] == "":
		message("Please select a section foreground color.")
		return
	elif theme["sectionBorder"] == None or theme["sectionBorder"] == "":
		message("Please select a section border color.")
		return
	elif theme["sectionHighlightBackground"] == None or theme["sectionHighlightBackground"] == "":
		message("Please select a section highlight background color.")
		return
	elif theme["sectionHighlightForeground"] == None or theme["sectionHighlightForeground"] == "":
		message("Please select a section highlight foreground color.")
		return
	elif theme["questionBackground"] == None or theme["questionBackground"] == "":
		message("Please select a question background color.")
		return
	elif theme["questionForeground"] == None or theme["questionForeground"] == "":
		message("Please select a question foreground color.")
		return
	elif theme["questionBorder"] == None or theme["questionBorder"] == "":
		message("Please select a question border color.")
		return

	# First go through and validate the form		
	totalSections = 0
	for row in questions:
		if row["view"] == "Forms/Questions/section/editor":
			totalSections += 1
			if row["viewParams"]["name"] == "":
				row["viewParams"]["error"] = "Please enter in a name."
				message("Please enter in a name for all sections.")
				return
			else:
				row["viewParams"]["error"] = ""
		elif row["view"] == "Forms/Questions/question/editor":
			questionType = row["viewParams"]["type"]
			optionsTmp = row["viewParams"]["options"]
			settingsTmp = row["viewParams"]["settings"]
			validate = getQuestionType(questionType).validateEditor(optionsTmp, settingsTmp)
			
			if row["viewParams"]["question"] == "":
				row["viewParams"]["error"] = "Please enter in a question."
				message("Please enter in a name for all questions.")
				return
			elif validate != "":
				row["viewParams"]["error"] = validate
				message("Please correct the highlighted questions.")
				return
			else:
				row["viewParams"]["error"] = ""

	# Now save the form to the database
	txId = system.db.beginTransaction()
	try:
		uuid = str(UUID.randomUUID())
		formId = system.db.runNamedQuery(path="Forms/Forms/Add", parameters={"folderId":folderId, "uuid":uuid, "name":name, "description":description, "revision":revision, "createdBy":user}, getKey=True, tx=txId)
		
		addSettings(txId, "formId", formId, settings, "Forms/Forms/Settings/Add%s" % databaseSuffix(), "general")
		addSettings(txId, "formId", formId, theme, "Forms/Forms/Settings/Add%s" % databaseSuffix(), "theme")
		
		sectionIds = []
		sectionIdsToUpdate = {}
		optionIdsToUpdate = {}
		for row in questions:
			if row["view"] == "Forms/Questions/section/editor":
				index = row["viewParams"]["index"]["section"]
				name = row["viewParams"]["name"]
				description = row["viewParams"]["description"]
				action = row["viewParams"]["action"]["action"]
				nextSection = row["viewParams"]["action"]["next_section"]
				
				if action == "none":
					if index < (totalSections - 1):
						action = "section"
						nextSection = index + 1
					else:
						action = "submit"
						nextSection = None						 
				
				sectionId = system.db.runNamedQuery(path="Forms/Forms/Sections/Add", parameters={"formId":formId, "index":index, "name":name, "description":description, "action":action}, getKey=True, tx=txId)
				sectionIds.append(sectionId)
				if nextSection != None:
					sectionIdsToUpdate[sectionId] = nextSection
			elif row["view"] == "Forms/Questions/question/editor":
				questionType = row["viewParams"]["type"]
				index = row["viewParams"]["index"]["question"]
				question = row["viewParams"]["question"]
				icon = row["viewParams"]["icon"]
				required = row["viewParams"]["required"]
				options = row["viewParams"]["options"]
				settings = row["viewParams"]["settings"]
				
				questionId = system.db.runNamedQuery(path="Forms/Forms/Questions/Add", parameters={"sectionId":sectionId, "index":index, "type":questionType, "question":question, "required":required, "icon":icon}, getKey=True, tx=txId)
				
				for optionRow in options:
					index = optionRow["index"]
					option = optionRow["option"]
					other = optionRow["other"]
					action = optionRow["action"]["action"]
					nextSection = optionRow["action"]["next_section"]
					
					optionId = system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Add", parameters={"questionId":questionId, "index":index, "option":option, "other":other, "action":action}, getKey=1, tx=txId)
					if nextSection != None:
						optionIdsToUpdate[optionId] = nextSection
				
				addSettings(txId, "questionId", questionId, settings, "Forms/Forms/Questions/Settings/Add%s" % databaseSuffix())
		
		for sectionId in sectionIdsToUpdate:
			system.db.runNamedQuery(path="Forms/Forms/Sections/Update Next Section", parameters={"sectionId":sectionId, "nextSectionId":sectionIds[sectionIdsToUpdate[sectionId]]}, tx=txId)
			
		for optionId in optionIdsToUpdate:
			system.db.runNamedQuery(path="Forms/Forms/Questions/Options/Update Next Section", parameters={"optionId":optionId, "nextSectionId":sectionIds[optionIdsToUpdate[optionId]]}, tx=txId)
		
		if id > -1:
			deleteForm(self, id)
				
		system.db.commitTransaction(txId)
	except:
		system.db.rollbackTransaction(txId)
		system.util.getLogger("Ignition Forms").info(traceback.format_exc())
		message("Error adding form. Please try again.")
		return
	finally:
		system.db.closeTransaction(txId)
	
	navigateHome()

def addSettings(txId, key, keyId, settings, query, category=None):
	import numbers
	for settingKey in settings:
		setting = settings[settingKey]
		valueNumber = None
		valueString = None
		valueBlob = None
		
		if isDict(setting):
			if setting["type"] == "media":
				media = getMedia(setting)
				valueBlob = media["fileBytes"]
				valueString = media["fileName"]
				valueNumber = media["fileSize"]
				clearTemporaryMedia(setting)
			elif setting["type"] == "number":
				valueNumber = setting
			else:
				if setting != None:
					valueString = str(setting)
		elif isinstance(setting, numbers.Number):
			valueNumber = setting
		else:
			if setting != None:
				valueString = str(setting)
		
		if category == None:
			system.db.runNamedQuery(path=query, parameters={key:keyId, "setting":settingKey, "valueNumber":valueNumber, "valueString":valueString, "valueBlob":valueBlob}, tx=txId)
		else:
			system.db.runNamedQuery(path=query, parameters={key:keyId, "setting":settingKey, "category":category, "valueNumber":valueNumber, "valueString":valueString, "valueBlob":valueBlob}, tx=txId)

def validateForm(self, props, currentQuestions, action):
	nextSection = None
	repeatSection = None
	repeatValue = None
	submit = False
	
	if action != "back" and action != "save":
		for row in currentQuestions:
			if row["view"] == "Forms/Questions/Submitter":
				name = row["viewParams"]["name"]
				if name == "":
					row["viewParams"]["error"] = "Please enter in your name"
					message("Please correct the highlighted questions.")
					return
				else:
					row["viewParams"]["error"] = ""
			elif row["view"] == "Forms/Questions/question/viewer":
				required = row["viewParams"]["required"]
				options = row["viewParams"]["options"]
				settings = row["viewParams"]["settings"]
				value = row["viewParams"]["value"]
				validate = getQuestionType(row["viewParams"]["type"]).validate(required, options, settings, value)
				if validate != "":
					row["viewParams"]["error"] = validate
					message("Please correct the highlighted questions.")
					return
				else:
					row["viewParams"]["error"] = ""
	
	formQuestions = copyArray(props.formQuestions)
	for row in currentQuestions:
		index = row["viewParams"]["index"]["index"]
		
		if row["view"] == "Forms/Questions/Submitter":
			formQuestions[index]["viewParams"]["name"] = row["viewParams"]["name"]
		elif row["view"] == "Forms/Questions/section/viewer":
			if row["viewParams"]["action"]["action"] == "submit":
				submit = True
			elif row["viewParams"]["action"]["action"] == "section" and row["viewParams"]["action"]["next_section"] != None:
				nextSection = row["viewParams"]["action"]["next_section"]
		elif row["view"] == "Forms/Questions/question/viewer":
			value = row["viewParams"]["value"]
			settings = row["viewParams"]["settings"]
			
			if isDict(value) and value and "action" in value:
				if value["action"]["action"] == "submit":
					submit = True
				elif value["action"]["action"] == "section" and value["action"]["next_section"] != None:
					nextSection = value["action"]["next_section"]
					submit = False

			result = getQuestionType(row["viewParams"]["type"]).repeatSection(settings, value)
			if result["repeat"] and result["section"] > row["viewParams"]["index"]["section"]:
				repeatSection = result["section"]
				repeatValue = int(result["value"])
			
			formQuestions[index]["viewParams"]["value"] = value
			
	if repeatSection != None:
		repeatAdd = False
		maxRepeatValue = repeatValue
		sectionStartIndex = None
		sectionStopIndex = None
		for row in formQuestions:
			if row["view"] in ["Forms/Questions/section/viewer", "Forms/Questions/question/viewer"] and row["viewParams"]["index"]["section"] == repeatSection:
				if row["view"] == "Forms/Questions/section/viewer":
					if row["viewParams"]["index"]["sectionSequence"] == 0 and row["viewParams"]["index"]["sectionRepeat"] != repeatValue:
						maxRepeatValue = row["viewParams"]["index"]["sectionRepeat"]
						repeatAdd = True
				
					sectionStartIndex = row["viewParams"]["index"]["index"]
					if repeatAdd:
						row["viewParams"]["index"]["sectionRepeat"] = repeatValue
				
				sectionStopIndex = row["viewParams"]["index"]["index"]
		
		if repeatAdd:
			diffRepeatValue = repeatValue - maxRepeatValue
			for i in range(diffRepeatValue):
				sectionSequence = maxRepeatValue + i
				newSection = copyArray(formQuestions[sectionStartIndex:sectionStopIndex+1])
				for row in newSection:
					row["viewParams"]["index"]["sectionSequence"] = sectionSequence
					if "type" in row["viewParams"]:
						row["viewParams"]["value"] = getQuestionType(row["viewParams"]["type"]).getDefaultValue(row["viewParams"]["settings"])
					else:
						row["viewParams"]["value"] = None
				formQuestions[sectionStopIndex+1+(i*len(newSection)):sectionStopIndex+1+(i*len(newSection))] = newSection
					
			for i in range(len(formQuestions)):
				row = formQuestions[i]
				row["viewParams"]["index"]["index"] = i
	
	newPaginator = copyDictionary(props.paginator)
	
	if submit and (newPaginator["currentSectionSequence"] + 1) < newPaginator["currentSectionRepeat"]:
		submit = False
	
	if action == "save":
		submit = False
	elif action == "back":
		submit = False
		
		if newPaginator["currentSectionSequence"] > 0:
			newPaginator["currentSectionSequence"] -= 1
		elif len(newPaginator["previousSections"]):
			previousSection = newPaginator["previousSections"][-1]
			newPaginator["currentSection"] = previousSection
			newPaginator["previousSections"].pop()
							
			for row in formQuestions:
				if row["view"] == "Forms/Questions/section/viewer" and row["viewParams"]["index"]["section"] == previousSection:
					newPaginator["currentSectionSequence"] = row["viewParams"]["index"]["sectionRepeat"] - 1
					newPaginator["currentSectionRepeat"] = row["viewParams"]["index"]["sectionRepeat"]
					break
	elif action == "next":
		if not submit:
			if nextSection != None and nextSection == newPaginator["currentSection"]:
				nextSection = None
				
			if nextSection == None and (newPaginator["currentSection"] + 1) < newPaginator["sections"]:
				nextSection = newPaginator["currentSection"] + 1
			
			if nextSection == None and (newPaginator["currentSectionSequence"] + 1) == newPaginator["currentSectionRepeat"]:
				submit = True
			else:
				if newPaginator["currentSectionRepeat"] > 1 and (newPaginator["currentSectionSequence"] + 1) < newPaginator["currentSectionRepeat"]:
					newPaginator["currentSectionSequence"] += 1
				else:
					newPaginator["previousSections"].append(newPaginator["currentSection"])
					newPaginator["currentSection"] = nextSection
				
					for row in formQuestions:
						if row["view"] == "Forms/Questions/section/viewer" and row["viewParams"]["index"]["section"] == nextSection:
							newPaginator["currentSectionSequence"] = 0
							newPaginator["currentSectionRepeat"] = row["viewParams"]["index"]["sectionRepeat"]
							break
	elif action == "submit":
		submit = True
	
	props.formQuestions = formQuestions
		
	(responseId, error) = insertUpdateForm(self, props)
	if error != "":
		message(error)
	else:	
		if submit:
			submitForm(self, props, responseId)
			props.submitted = True
		else:
			self.view.refreshBinding("custom.data")
			props.paginator = newPaginator
			system.perspective.navigate(url="?uuid=%s&id=%d#targetTop" % (self.view.custom.uuid, responseId))

def clearForm(self):
	if self.props.instances != None:
		for row in self.props.instances:
			if "value" in row["viewParams"]:
				if row["viewParams"]["value"] != None and isDict(row["viewParams"]["value"]) and row["viewParams"]["value"]["type"] == "media":
					clearTemporaryMedia(row["viewParams"]["value"])
		
		for row in self.view.custom.formQuestions:
			if "value" in row["viewParams"]:
				if row["viewParams"]["value"] != None and isDict(row["viewParams"]["value"]) and row["viewParams"]["value"]["type"] == "media":
					clearTemporaryMedia(row["viewParams"]["value"])
		
		if self.view.custom.responseId != None:
			deleteFormResponse(self, self.view.custom.responseId)
		
		self.view.custom.submitted = False
		newPaginator = copyDictionary(self.view.custom.paginator)
		newPaginator["currentSection"] = 0
		newPaginator["previousSections"] = []
		newPaginator["currentSectionSequence"] = 0
		newPaginator["currentSectionRepeat"] = 1
		self.view.custom.paginator = newPaginator
		system.perspective.navigate(url="?uuid=%s&id=-1#targetTop" % (self.view.custom.uuid))

def insertUpdateForm(self, props):
	import traceback
	
	formId = props.id
	questions = props.formQuestions
	responseId = props.responseId
	
	submittedBy = None
	for row in questions:			
		if row["view"] == "Forms/Questions/Submitter":
			submittedBy = row["viewParams"]["name"]	
			break
			
	# Now save the form response to the database
	txId = system.db.beginTransaction()
	try:
		if responseId == None or responseId == -1:
			responseId = system.db.runNamedQuery(path="Forms/Forms/Response", parameters={"formId":formId, "startedBy":submittedBy, "deviceId":self.session.props.device.identifier, "ipAddress":self.session.props.address}, getKey=True, tx=txId)
		else:
			system.db.runNamedQuery(path="Forms/Forms/Response Update", parameters={"id":responseId, "startedBy":submittedBy, "deviceId":self.session.props.device.identifier, "ipAddress":self.session.props.address}, tx=txId)		

		# V2 gets all of the current question values for reference
		questionValues = []
		for row in questions:
			if row["view"] == "Forms/Questions/question/viewer":
				questionValues.append({"index":row["viewParams"]["index"], "question":row["viewParams"]["question"], "value":row["viewParams"]["value"]})

		for row in questions:
			if row["view"] == "Forms/Questions/question/viewer":
				id = row["viewParams"]["id"]
				
				try:
					version = getQuestionType(row["viewParams"]["type"]).VERSION
				except:
					version = 1
				
				if version == 2:
					parameters = getQuestionType(row["viewParams"]["type"]).getValue(row["viewParams"]["settings"], row["viewParams"]["value"], questionValues)
				else:
					parameters = getQuestionType(row["viewParams"]["type"]).getValue(row["viewParams"]["settings"], row["viewParams"]["value"])
				
				questionResponseId = system.db.runNamedQuery(path="Forms/Forms/Questions/Response Exists", parameters={"responseId":responseId, "questionId":id, "sequence":row["viewParams"]["index"]["sectionSequence"]}, tx=txId)
				if questionResponseId == None:
					parameters["responseId"] = responseId
					parameters["questionId"] = id
					parameters["sequence"] = row["viewParams"]["index"]["sectionSequence"]
					system.db.runNamedQuery(path="Forms/Forms/Questions/Response Insert%s" % databaseSuffix(), parameters=parameters, tx=txId)
				else:
					parameters["id"] = questionResponseId
					system.db.runNamedQuery(path="Forms/Forms/Questions/Response Update%s" % databaseSuffix(), parameters=parameters, tx=txId)
				
		system.db.commitTransaction(txId)
	except:
		system.db.rollbackTransaction(txId)
		system.util.getLogger("Ignition Forms").info(traceback.format_exc())
		return (responseId, "Error adding form response. Please try again.")
	finally:
		system.db.closeTransaction(txId)
	
	return (responseId, "")

def submitForm(self, props, responseId):
	questions = props.formQuestions
	
	submittedBy = None
	for row in questions:			
		if row["view"] == "Forms/Questions/Submitter":
			submittedBy = row["viewParams"]["name"]	
			break
			
	system.db.runNamedQuery(path="Forms/Forms/Response Submit", parameters={"id":responseId, "submittedBy":submittedBy})

def deleteForm(self, id):
	user = getUser(self)
	system.db.runNamedQuery(path="Forms/Forms/Delete", parameters={"id":id, "retiredBy":user})
	refreshForms()
	
def deleteFormResponse(self, id):
	user = getUser(self)
	system.db.runNamedQuery(path="Forms/Forms/Response Delete", parameters={"id":id, "retiredBy":user})
	refreshForms()
	
def refreshAll():
	refreshFolders()
	refreshForms()

def refreshFolders():
	system.perspective.sendMessage(messageType="folder-refresh")

def refreshForms():
	system.perspective.sendMessage(messageType="form-refresh")
	
def getQuestionTypes():
	import inspect
	ret = []
	for clsName, cls in inspect.getmembers(Forms.types):
		if cls.__class__.__name__ in ["ProjectScriptModule", "JythonConsole$ConsoleModule"]:
			ret.append({"type":cls.TYPE, "icon":cls.ICON, "name":cls.NAME})
	ret.sort(key=lambda x:x["name"])
	return ret
	
def getQuestionType(questionType):
	import inspect
	for clsName, cls in inspect.getmembers(Forms.types):
		if cls.__class__.__name__ in ["ProjectScriptModule", "JythonConsole$ConsoleModule"]:
			if cls.TYPE == questionType:
				return cls
	return None
	
def addTemporaryMedia(fileName, fileSize, fileBytes):
	mediaId = system.db.runNamedQuery(path="Forms/Media/Add%s" % databaseSuffix(), parameters={"mediaName":fileName, "mediaSize":fileSize, "mediaBytes":fileBytes}, getKey=1)
	return {"type":"media", "category":"media", "fileName":fileName, "fileSize":fileSize, "fileLocation":mediaId}

def clearTemporaryMedia(media):
	if media != None:
		if media["type"] == "media" and media["category"] == "media" and media["fileLocation"] != None:
			system.db.runNamedQuery(path="Forms/Media/Delete", parameters={"mediaId":media["fileLocation"]})
	return {
		"type": "media",
		"category": None,
		"fileSize": None,
		"fileName": None,
		"fileLocation": None
	}

def getMedia(media):
	if media != None:
		res = None
		
		if media["category"] == "media":
			res = system.db.runNamedQuery(path="Forms/Media/Get", parameters={"mediaId":media["fileLocation"]})	
		elif media["category"] == "question":
			res = system.db.runNamedQuery(path="Forms/Forms/Questions/Settings/Get Blob", parameters={"settingId":media["fileLocation"]})
		elif media["category"] == "form":
			res = system.db.runNamedQuery(path="Forms/Forms/Settings/Get Blob", parameters={"settingId":media["fileLocation"]})
		elif media["category"] == "response":
			res = system.db.runNamedQuery(path="Forms/Forms/Responses/Get Blob", parameters={"settingId":media["fileLocation"]})
		
		if res != None and res.getRowCount():
			return {"fileName":res.getValueAt(0, "file_name"), "fileSize":res.getValueAt(0, "file_size"), "fileBytes":res.getValueAt(0, "file_bytes")}
	
	return {"fileName":None, "fileSize":None, "fileBytes":None}
	
def getMediaURL(value):
	if value == None or value["type"] != "media" or value["fileLocation"] == None:
		return ""
		
	projectName = system.perspective.getProjectInfo()["name"]
	return "/system/webdev/" + projectName + "/Forms/media?id=%d&category=%s" % (value["fileLocation"], value["category"])
	
def getMediaBytes(self, value):
	from java.util import Base64
	url = "%s%s" % (self.session.props.gateway.address, getMediaURL(value))
	client = system.net.httpClient()
	response = client.get(url)
	if response.good:
		blob = Base64.getEncoder().encodeToString(response.getBody())
		return blob
	return None

def downloadMedia(value):
	url = getMediaURL(value)
	system.perspective.navigate(url=url, newTab=True)

def getUser(self):
	user = self.session.props.auth.user.userName
	if user == None:
		user = "anonymous"
	return user

def message(message):
	params = {"message":message}
	system.perspective.openPopup(id="message", view="Forms/Message", params=params, title="Message", showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)
	
def confirm(params, question):
	params = {"question":question, "params":params}
	system.perspective.openPopup(id="confirm", view="Forms/Confirm", params=params, title="Confirm", showCloseIcon=True, draggable=True, resizable=True, modal=True, overlayDismiss=True)

def isDict(value):
	return str(type(value)) in ["<type 'com.inductiveautomation.perspective.gateway.script.PropertyTreeScriptWrapper$ObjectWrapper'>", "<type 'com.inductiveautomation.perspective.gateway.script.DotReferenceJythonMap'>"] or type(value) == dict

def isArray(value):
	return str(type(value)) in ["<type 'com.inductiveautomation.perspective.gateway.script.PropertyTreeScriptWrapper$ArrayWrapper'>"] or type(value) == list
	
def copyArray(items):
	ret = []
	for value in items:
		if isDict(value):
			ret.append(copyDictionary(value))
		elif isArray(value):
			ret.append(copyArray(value))
		else:
			ret.append(value)
	return ret
		
def copyDictionary(items):
	ret = {}
	for key in items:
		value = items[key]
		if isDict(value):
			ret[key] = copyDictionary(value)
		elif isArray(value):
			ret[key] = copyArray(value)
		else:
			ret[key] = value
	return ret
