# https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules
from exchange.cmms.common.dataclass.cron import field
#from exchange.cmms.cron import fields
import re

def stringToDict(schedule_string):
	"""Parse the cron schedule string into a pydict to work with the CronScheduleBuilder popup
		
	Args:
		schedule_string: cron job schedule string (format: "* * * * *")
	Returns:
		pyDict of schedule where keys are the field names and the values are:
			- value: value of the string part in either a string format or list
			- reserved: bool flag indicating string had reserved characters
	"""
	def toField(key, value):
		"""Inner function used to map the value to a key and check for cron reserved characters"""
		if value == None or value == '' or value == '*':
			value = '*'
			reserved = False
		else:
			reserved = re.search('[-/]', value) != None
			value = [int(v) for v in value.split(',')] if ',' in value else int(value)
			
		#return (key, {'value': value, 'reserved': reserved})
		return (key, str(value))
	keys = ['minute', 'hour', 'day_of_month', 'month', 'day_of_week'] #fields.getKeys()
	values = schedule_string.strip().split(' ')
	return dict(map(toField, keys, values)) if schedule_string != 'custom' else dict(zip(keys, ['*', '*', '*', '*', '*']))
	
def dictToString(schedule_dict):
	""" """
	return '{minute} {hour} {day_of_month} {month} {day_of_week}'.format(**schedule_dict)
	
def isValidSchedule(schedule_dict):
	""" """
	pass