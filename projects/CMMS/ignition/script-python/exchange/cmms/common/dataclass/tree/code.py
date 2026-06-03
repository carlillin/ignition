class Node:
	"""Node class for the perspective tree component
	
	Args:
		-
		-
		-
	"""
	def __init__(self, label, expanded=False, items=[], **data):
		self.label = str(label)
		self.expanded = expanded
		self.data = dict(**data)
		self.items = [self.fromJson(i).props for i in items if i['id'] != None] if items != None else []
		if str(self.data.get('item', 'equipment')) != 'equipment':
			self.items.append(AddNode('equipment', self.data['id']).props)
		
	@property
	def props(self):
		return dict(self.__dict__)
		
	@staticmethod
	def fromJson(obj):
		return Node(**obj)
	
class AddNode:
	""" """
	def __init__(self, item, parentId=None):
		self.label = 'Add {0}'.format(item.capitalize())
		self.expanded = False
		self.items = []
		self.data = {'action': 'create', 'item': item, 'parent_id': parentId}
		self.icon = {'path':'material/add', 'color':'#46E385', 'style':{}}
		
	@property
	def props(self):
		return dict(self.__dict__)
		
	
