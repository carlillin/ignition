# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class WorkOrders(BaseTestKitClass):
	_query = 'Work Order'
	_keys = ['name', 'equipment']
	_data = [
		['WorkOrder A', ['Equipment A', 'Equipment B']]
		, ['WorkOrder B', ['Equipment C', 'Equipment D']]
		, ['WorkOrder C', ['Equipment A', 'Equipment B', 'Equipment C', 'Equipment D']]
		, ['WorkOrder D', []]
	]
	
	@classmethod
	def getEquipmentId(cls, name):
		""" """
		from exchange.cmms.common.configs import DB_TYPE, QUERY_PATH
		path = QUERY_PATH.format(DB_TYPE, 'TestKit').format('Get Equipment Id')
		return system.db.runNamedQuery(path, {'name': name})
	
	@classmethod
	def getTestKitData(cls):
		"""Return the objects to insert into the database"""
		data = list()
		for i in cls._data:
			equipment = [cls.getEquipmentId(name) for name in i[1]]
			equipment = str(equipment) if all(equipment) else '[]'
			data.append(dict(zip(cls._keys, [i[0], equipment])))
		return data
		