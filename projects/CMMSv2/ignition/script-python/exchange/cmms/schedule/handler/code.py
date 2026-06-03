# Imports
from exchange.cmms.common.dataclass.enum.enum import ScheduleType
from exchange.cmms.common.dataclass.engine import Engine
from exchange.cmms.common.configs import ENGINE_NAME

# Handler Functions
def schedule(scheduleType, task, period):
	"""Schedule a task on the engine
	
	Args:
		schedulingEngine: engine to schedule task on
		scheduleType: how to schedule the task on the engine
		task: thing being performed
		period: period of scheduling 
	Returns:
		None
	"""
	schedule = {'scheduled': None, 'taskId': None}
	if not ScheduleType.isValue(scheduleType):
		raise Exception("'{0}' is not a valid schedule type ({1}).".format(scheduleType, ', '.join(ScheduleType.getValues())))

	engine = Engine(ENGINE_NAME)	
	if scheduleType == 'one-shot':
		engine.executeOnce(task, int(period*1000))
		schedule['scheduled'] = True
	
	elif scheduleType == 'cron':
		schedule['taskId'] = engine.scheduleTask(task.taskName, task, period)
		schedule['scheduled'] = True
	elif scheduleType == 'equipment-runtime':
		schedule['taskId'] = engine.scheduleTask(task.taskName, task, '*/15 * * * *')
		schedule['scheduled'] = True
	else:
		raise Exception("'{0}' scheduling method not implemented.".format(scheduleType))
	
	return schedule
	
def unSchedule(taskId):
	"""Unschedule as task from the engine
	
	Args:
		taskId: taskId to unschedule on the execution engine
	Returns:
		None
	"""
	engine = Engine(ENGINE_NAME)
	engine.unScheduleTask(taskId)
	return None
	