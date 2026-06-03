def updateBindings(obj, *toUpdate):
	"""Helper function to update multiple bindings for the object
	
	Args:
		obj: obj where binding is being updated
		toUpdate: bindings to update for the obj
	Returns:
		None
	"""
	for binding in toUpdate:
		obj.refreshBinding(binding)
	return None