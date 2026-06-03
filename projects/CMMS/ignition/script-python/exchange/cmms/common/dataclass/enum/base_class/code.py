class RequiredData:
	@classmethod
	def getMembers(cls):
		""" """
		return [variable for variable in vars(cls) if not callable(getattr(cls, variable)) and not variable.startswith('__')]
		
	@classmethod
	def getValues(cls):
		""" """
		return [getattr(cls, variable) for variable in vars(cls) if not callable(getattr(cls, variable)) and not variable.startswith('__')]
		
	@classmethod
	def isValue(cls, value):
		""" """
		return value in cls.getValues()
		
	@classmethod
	def isMember(cls, member):
		""" """
		return member in cls.getMembers()
		
	@classmethod
	def getOptions(cls, exclude=[]):
		""" """
		toDropdownOption = lambda mbr: {'label': mbr.replace('_', ' '), 'value': getattr(cls, mbr)}
		return [toDropdownOption(member) for member in cls.getMembers() if member not in exclude]