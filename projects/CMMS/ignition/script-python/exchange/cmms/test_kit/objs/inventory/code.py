# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Inventorys(BaseTestKitClass):
	_query = 'Inventory'
	_keys = ['location', 'identifier']
	_data = [
		['Location A', 8]
		, ['Location B', 15]
		, ['Location C', 6]
		, ['Location D', 7]
	]
	
	@classmethod
	def getTestKitData(cls):
		"""Return the objects to insert into the database"""
		from uuid import uuid4
		data = list()
		for i in cls._data:
			for _ in range(i[1]):
				data.append(dict(zip(cls._keys, [i[0], str(uuid4())])))
		return data
