# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Vendors(BaseTestKitClass):
	_query = 'Vendor'
	_keys = ['name']
	_data = [
		['Vendor A']
		, ['Vendor B']
		, ['Vendor C']
		, ['Vendor D']
		]
