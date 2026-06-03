from exchange.cmms.common.dataclass.marker import Marker
from exchange.cmms.db import catalog

def getCenterPoint():
	"""Get the center point of the site coordinates
	
	Args:
		coordinate: lat/lng of coordinates in degress
	Returns:
		tuple of center point lat/lng in degrees
	"""
	coordinates = catalog.get('Site Locations')
	n = len(coordinates)
	try:
		lat = float(sum(map(lambda x: x[0], coordinates)))/n
		lng = float(sum(map(lambda x: x[1], coordinates)))/n
	except:
		lat, lng = 0, 0
	precision = lambda value: float('{0:.2f}'.format(value))
	return {'lat': precision(lat), 'lng': precision(lng)}
	
def getBounds():
	"""Get the center point of the site coordinates
	
	Args:
		coordinate: lat/lng of coordinates in degress
	Returns:
		tuple of center point lat/lng in degrees
	"""
	coordinates = catalog.get('Site Locations')
	n = len(coordinates)
	try:
		lats = map(lambda x: x[0], coordinates)
		lngs = map(lambda x: x[1], coordinates)
	except:
		lats, lngs = [-180, 180], [-180, 180]
	precision = lambda value: float('{0:.2f}'.format(value))
	return {'corner1': {'lat': precision(min(lats)), 'lng': precision(min(lngs))}, 'corner2': {'lat': precision(max(lats)), 'lng': precision(max(lngs))}}
	
def getMarkers():
	"""Get the site markers with lat/lngs assigned for the map
	
	Returns:
		list of markers
	"""
	items = catalog.get('Sites')
	markers = [Marker(**obj).toDict() for obj in items]
	return markers