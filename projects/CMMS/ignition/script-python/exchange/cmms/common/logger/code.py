class Logger:
	""" """
	_name = 'CMMS.{0}'
	def __init__(self, name):
		self.logger = system.util.getLogger(self._name.format(name.replace('_', ' ').title().replace(' ', '-')))
		
	def info(self, message):
		""" """
		self.logger.info(str(message))
		return None