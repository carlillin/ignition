# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Sites(BaseTestKitClass):
	_query = 'Site'
	_keys = ['name', 'lat', 'lng']
	_data = [
		['Site A', 38.65, -81.19]
		, ['Site B', 39.75, -65.02]
		, ['Site C', -27.14, 100.95]
		, ['Site D', None, None]
	]