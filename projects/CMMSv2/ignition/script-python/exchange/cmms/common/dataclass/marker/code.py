class Marker:
	""" """
	def __init__(self, name, lat, lng, **properties):
		self.name = name
		self.properties = dict(**properties)
		self.enabled = True
		self.lat = lat
		self.lng = lng
		self.opacity = 1
		self.icon = {
			'path': 'material/location_on'
			, 'color': '#4190F7'
			, 'rotate': 0
			, 'size': {
				'height': 36
				, 'width': 36
			}
		}
		self.event = {
			'stopPropagation': False
		}
		self.tooltip = {
			'content': {
				'text': name
				, 'view': {'path': '', 'params': {}}
			}
			, 'direction': 'auto'
			, 'permanent': False
			, 'sticky': False
			, 'opacity': 1
		}
		self.popup = {
			'enabled': False
			, 'content': {
				'text': ''
				, 'view': {'path': '', 'params': {}}
			}
			, 'width': {'max': 300, 'min': 50}
			, 'height': {'max': None}
			, 'pan': {'auto': True}
			, 'closeButton': True
			, 'autoClose': True
			, 'closeOnEscapeKey': True
			, 'closeOnClick': None
		}
		
	def toDict(self):
		"""Return class in dict format"""
		return dict(self.__dict__)