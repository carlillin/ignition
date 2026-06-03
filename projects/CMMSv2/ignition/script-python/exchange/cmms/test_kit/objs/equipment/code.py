# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Equipments(BaseTestKitClass):
	_query = 'Equipment'
	_keys = ['name', 'site', 'vendor', 'tag_path']
	_data = [
		['Equipment A', 'Site A', 'Vendor A', None]
		, ['Equipment B', 'Site A', 'Vendor B', None]
		, ['Equipment C', 'Site B', 'Vendor C', None]
		, ['Equipment D', 'Site C', 'Vendor C', None]
		, ['Equipment E', 'Site C', 'Vendor D', 'CMMS_TestKit']
	]
	
	@classmethod
	def doOtherStuff(cls):
		"""Create equipment tag for test data"""
		from exchange.cmms.tag import handler
		for obj in cls._data:
			if obj[-1] != None:
				handler.create(obj[-1], obj[0])
		return None
