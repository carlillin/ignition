class SearchTranslator:
	_translator = {
		'<': '<'
		, '>': '>'
		, '=': '='
		, '==': '=='
		, ';': ';'
		, '0': '0'
		, '1': '1'
		, '2': '2'
		, '3': '3'
		, '4': '4'
		, '5': '5'
		, '6': '6'
		, '7': '7'
		, '8': '8'
		, '9': '9'
	}
	
	@classmethod
	def getTranslator(cls):
		""" """
		return cls._translator.copy()
		
	@classmethod
	def translate(cls, text):
		""" """
		translator = cls.getTranslator()
		legal_characters = translator.keys()
		return ''.join([translator.get(t) for t in text if t in legal_characters]).strip()