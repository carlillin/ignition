from exchange.cmms.common.dataclass.enum.base_class import RequiredData

class LocationMethod(RequiredData):
	""" """
	LIFO = 'LIFO'
	FIFO = 'FIFO'
	
class ScheduleType(RequiredData):
	""" """
	No_Schedule = 'no-schedule'
	Equipment_Runtime = 'equipment-runtime'
	Cron = 'cron'
	One_Shot = 'one-shot'
	
class WorkOrderStatus(RequiredData):
	""" """
	Issued = 'issued'
	In_Progress = 'in-progress'
	On_Hold = 'on-hold'
	Complete = 'complete'
	
class EquipmentStatus(RequiredData):
	""" """
	Running = 'Running'
	Maintenance = 'Maintenance'
	Downtime = 'Downtime'
	Idle = 'Idle'