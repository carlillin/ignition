# Imports
from exchange.cmms.common.configs import UDT_TYPE_ID

class UdtDefinition:
	"""UDT Definition Class, used for creating instances of the equipment tag"""
	_tagType = 'UdtInstance'
	def __init__(self, name):
		self.name = name
		self.typeId = UDT_TYPE_ID
		self.tagType = self._tagType
		self.parameters = {}
		
	@property
	def props(self):
		"""Return the definition of this udt instance as a dict"""
		return dict(self.__dict__)