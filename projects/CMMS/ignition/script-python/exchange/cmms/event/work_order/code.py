# Imports
from exchange.cmms.schedule.tasks import CronScheduleTask, RuntimeScheduleTask
from exchange.cmms.schedule import handler as ScheduleHandler
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
def create(name, description, steps, scheduleType, schedule, equipment, completionTime):
	"""Create a new work order"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		workorder = DbHandler.get('work_order')
		
		# Insert into db
		result = workorder.create(name, description, steps, scheduleType, schedule, equipment, completionTime, txId)

		# Create task
		if scheduleType == 'cron':
			task = CronScheduleTask(name, result)
		elif scheduleType == 'equipment-runtime':
			task = RuntimeScheduleTask(name, result)
		elif scheduleType == 'no-schedule':	
			task = None
		else:
			raise Exception("Invalid scheduleType entered: '{0}'.".format(scheduleType))
		
		# Schedule task if necessary
		if task != None:
			scheduled = ScheduleHandler.schedule(scheduleType, task, schedule)
			workorder.setScheduleId(result, scheduled['taskId'], txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error creating work order.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error
	
def update(id, name, description, steps, scheduleType, schedule, equipment, completionTime, active):
	"""Update an existing work order"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		workorder = DbHandler.get('work_order')
		
		# Get the current workorder definition
		definition = workorder.get(id)
		
		# Update work order
		result = workorder.update(id, name, description, steps, scheduleType, schedule, equipment, completionTime, active, txId)
		
		# Check if schedule has changed
		if (definition['schedule'] != schedule) or (definition['schedule_type'] != scheduleType):
			# Get current scheduleId
			currentScheduleId = workorder.getScheduleId(id)
			
			# Unschedule existing task
			if currentScheduleId != None:
				ScheduleHandler.unSchedule(currentScheduleId)
				workorder.setScheduleId(id, None, txId)
				
			# Create task
			if scheduleType == 'cron':
				task = CronScheduleTask(name, id)
			elif scheduleType == 'equipment-runtime':
				task = RuntimeScheduleTask(name, id)
			elif scheduleType == 'no-schedule':	
				task = None
			else:
				raise Exception("Invalid scheduleType entered: '{0}'.".format(scheduleType))
			
			# Schedule task if necessary
			if task != None:
				scheduled = ScheduleHandler.schedule(scheduleType, task, schedule)
				workorder.setScheduleId(id, scheduled['taskId'], txId)
		
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error updating work order.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error
	
def delete(id):
	"""Delete a work order"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		workorder = DbHandler.get('work_order')
		
		# Get the scheduleId
		scheduleId = workorder.getScheduleId(id)
		
		# Unschedule
		if scheduleId != None:
			ScheduleHandler.unSchedule(scheduleId)
			
		# Delete work order
		result = workorder.delete(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting work order.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error