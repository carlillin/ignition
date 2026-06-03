# Imports
from abc import ABCMeta

# Class
class BaseTestKitClass(object):
	""" """
	__metaclass__ = ABCMeta
	_query = None
	_keys = []
	_data = []
	
	@classmethod
	def getTestKitQuery(cls):
		"""Return the test kit query class"""
		return cls._query
		
	@classmethod
	def getTestKitData(cls):
		"""Return the objects to insert into the database"""
		return [dict(zip(cls._keys, item)) for item in cls._data]
		
	@classmethod
	def doOtherStuff(cls):
		"""Other actions to execute"""
		pass
