from abc import ABCMeta
import re

class CronField(object):
	__metaclass__ = ABCMeta
	pattern = ''
	key = 'CronField'
	position = -1
	
	@classmethod
	def isValid(cls, string):
		"""Check to see is vliad by matching the pattern
		
		Args:
			string string to check
		Returns:
			bool
		"""
		if bool(string):
			return re.search(cls.pattern, string) != None
		else:
			return False
		
	@classmethod
	def getKey(cls):
		"""Get the cron field class key"""
		return cls.key
		
	@classmethod
	def getKeyAndPosition(cls):
		"""Get the cron field key and position for ordering"""
		return {'position': cls.position, 'key': cls.key}
		
	@staticmethod
	def isSubclass(obj):
		"""Check if input obj is the same instance type"""
		return isinstance(obj, (type, CronField))
		
class Minute(CronField):
	position = 0
	pattern = '^(\*|[1-5]?[0-9](-[1-5]?[0-9])?)(\/[1-9][0-9]*)?(,(\*|[1-5]?[0-9](-[1-5]?[0-9])?)(\/[1-9][0-9]*)?)*$'
	key = 'minute'
	
class Hour(CronField):
	position = 1
	pattern = '^(\*|(1?[0-9]|2[0-3])(-(1?[0-9]|2[0-3]))?)(\/[1-9][0-9]*)?(,(\*|(1?[0-9]|2[0-3])(-(1?[0-9]|2[0-3]))?)(\/[1-9][0-9]*)?)*$'
	key = 'hour'
	
class DayOfMonth(CronField):
	position = 2
	pattern = '^(\*|([1-9]|[1-2][0-9]?|3[0-1])(-([1-9]|[1-2][0-9]?|3[0-1]))?)(\/[1-9][0-9]*)?(,(\*|([1-9]|[1-2][0-9]?|3[0-1])(-([1-9]|[1-2][0-9]?|3[0-1]))?)(\/[1-9][0-9]*)?)*$'
	key = 'day_of_month'

class Month(CronField):
	position = 3
	pattern = '^(\*|([1-9]|1[0-2]?)(-([1-9]|1[0-2]?))?)(\/[1-9][0-9]*)?(,(\*|([1-9]|1[0-2]?)(-([1-9]|1[0-2]?))?)(\/[1-9][0-9]*)?)*$'
	key = 'month'
	
class DayOfWeek(CronField):
	position = 4
	pattern = '^(\*|[0-6](-[0-6])?)(\/[1-9][0-9]*)?(,(\*|[0-6](-[0-6])?)(\/[1-9][0-9]*)?)*$'
	key = 'day_of_week'