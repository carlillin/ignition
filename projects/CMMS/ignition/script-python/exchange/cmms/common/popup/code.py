def openPopup(id, view, position={}, modal=True, overlayDismiss=True, **params):
	"""Utility function to open popups
	
	Args:
		id: id of popup
		view: path to popup view (relative to 'Exchange/CMMS/Util/Popup')
		params: additional params to pass into the popup view
	Returns:
		None
	"""
	system.perspective.openPopup(
		id=id
		, view='Exchange/CMMS/Util/Popup/{0}'.format(view)
		, params = dict(**params)
		, position = position
		, showCloseIcon=False
		, draggable=False
		, resizable=False
		, modal=modal
		, overlayDismiss=overlayDismiss
		, viewportBound=True
	)
	return None