class CommonSchedules:
	"""Class containing the options for the common cron schedules"""
	_schedules = [
		{'label': 'Every Minute (* * * * *)', 'value': '* * * * *'}
		, {'label': 'Once per Hour (0 * * * *)', 'value': '0 * * * *'}
		, {'label': 'Once per Day (0 0 * * *)', 'value': '0 0 * * *'}
		, {'label': 'Once per Week (0 0 * * Sun)', 'value': '0 0 * * Sun'}
		, {'label': 'On the 1st of Every Month (0 0 1 * *)', 'value': '0 0 1 * *'}
		, {'label': 'On the last day of Every Month (0 0 L * *)', 'value': '0 0 L * *'}
		, {'label': 'Once per Quarter (0 0 1 */3 *)', 'value': '0 0 1 */3 *'}
		, {'label': 'Once per Year (0 0 1 1 *)', 'value': '0 0 1 1 *'}
		, {'label': 'Custom', 'value': 'custom'}
	]
	
	@classmethod
	def getSchedules(cls):
		"""Return the class schedules property"""
		return cls._schedules