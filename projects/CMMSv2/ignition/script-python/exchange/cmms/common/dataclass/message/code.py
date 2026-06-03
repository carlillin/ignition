from uuid import uuid4

class Message:
	"""Error message class"""
	def __init__(self, timeout=None):
		self.message = None
		self.sendable = False
		self.timeout = timeout
		self.messageId = str(uuid4())
		
	def __nonzero__(self):
		"""Boolean operator behavior"""
		return self.sendable
		
	def set(self, message):
		"""Set message and sendable variable to True"""
		self.message = message
		self.sendable = True
		return None
		
	def send(self):
		"""Send the perspective error message"""
		if bool(self):
			payload = {'message': self.message, 'timeout': self.timeout, 'messageId': self.messageId}
			system.perspective.sendMessage('cmms-message-open', payload)
		return None
		
	@classmethod
	def close(cls):
		"""Close the perspective error message"""
		system.perspective.sendMessage('cmms-message-close', {})
		return None
	
	@classmethod
	def clear(cls, messageId=None, sessionId=''):
		"""Close the perspective error message"""
		system.perspective.sendMessage('cmms-message-clear', {'messageId': messageId}, scope='session')
		return None
