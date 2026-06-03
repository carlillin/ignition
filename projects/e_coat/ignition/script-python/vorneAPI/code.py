#-----------------------------------------------------------------------------------------------#
#List of Vorne API
#-----------------------------------------------------------------------------------------------#
attributesAPI = '/rest/cpe/attributes/'
infoAPI = '/api/v0/device/'
tablesAPI = '/api/v0/tables/'
channelAPI = '/api/v0/channels/'

#-----------------------------------------------------------------------------------------------#
#Simplify version to decode JSON string
#-----------------------------------------------------------------------------------------------#
def decode(jsonString):
	res = system.util.jsonDecode(jsonString)
	return res

#-----------------------------------------------------------------------------------------------#
#Main Vorne HTTP Request function
#-----------------------------------------------------------------------------------------------#
def vorneHTTPGet(host, api):
	url = 'http://' + host + api
	return system.net.httpGet(url)


#-----------------------------------------------------------------------------------------------#
#Events Query Builder
#-----------------------------------------------------------------------------------------------#
#Filters can also include logical operators: "lt", "gt", "lte", "gte", "eq", and "neq" (e.g. event_id[neq]=9)
#GET api/v0/channels/shift/events?fields=shift_event_id,shift&production_day_number=19200&include=comments
	
	#fields: A list of fields to retrieve (e.g., fields=event_id,good_count)
	#Filter: 
	#group: A field to aggregate and return results by (e.g., group=shift_event_id). To aggregate all the events into a single event, use the special value "none" (e.g. group=none).
	#limit: Do not return more than this many separate events (e.g., limit=5).
	#offset: Determine where to start the list of events (e.g., offset=2). This is often used in combination with limit (e.g., limit=5,offset=2 will return the 3rd through 7th events).
	#sort: Sort (ascending or descending) by a certain field (e.g., sort=event_id). To sort in descending order, prepend a minus sign to the sort value (e.g. sort=-event_id).
	#chronological:If enabled (e.g., chronological=true), then events that were interrupted by another event will be shown as multiple event portions
	#include: Only supports the value include=comments.

def queryBuilder(fields,where='',sort=False,comments=False,group=False,limit=0,offset=0,chronological=False):
	delim = ','
	query = ''
	
	#Build fields query
	query = '?fields=' + delim.join(fields)
	
	#Build where query
	query = '?fields=' + delim.join(fields)

	#Build sort query
	if sort:
		query = query + '&sort=' + fields[0]
#	elif sort=='desc':
#		query = query + '&-sort=' + fields[0]
	
	#Build include comments query
	if comments:
		query = query + '&include=comments'
		
	#Build group query
	if group:
		query = query + '&group=' + fields[0]
	
	#Build limit query
	if limit>0:
		query = query + '&limit=' + str(limit)
		
	#Build offset query
	if offset>0:
		query = query + '&offset=' + str(offset)
		
	#Build chronological query
	if chronological:
		query = query + '&chronological=true'


		
	return query
#-----------------------------------------------------------------------------------------------#
#Vorne API GET request
#-----------------------------------------------------------------------------------------------#	
def table_query(host, query):
	base_url = "http://" + host + "/api/v0/tables/{}/records"
#	query = 'SELECT process_state_reason_display_name,start_time,duration FROM production_metric WHERE production_day_number=20092'
	return sql_to_url(host,base_url, query)

def channel_query(host, query):
	base_url = "http://" + host + "/api/v0/channels/{}/events"
#	query = 'SELECT process_state_reason_display_name,start_time,duration FROM shift WHERE production_day_number=20092'
	return sql_to_url(host,base_url, query)

#-----------------------------------------------------------------------------------------------#
#Vorne Data 
#-----------------------------------------------------------------------------------------------#	
def production_metric_records(host):
	production_day_number = str(currentProductionDayNumber(host))
	query = 'SELECT process_state_reason_display_name,start_time,duration FROM production_metric WHERE production_day_number=' + production_day_number
	fields = query.split("SELECT")[-1].split("FROM")[0].strip()
	res = table_query(host,query)
	data = system.util.jsonDecode(system.net.httpGet(res))['data']['records']
	columns = fields.split(",")
	array = []
	itemCount = 0

	try:
		for item in data:
			key = {}
			fieldsCount = 0
			for column in columns:
				key[column]=item[fieldsCount]
				fieldsCount = fieldsCount + 1
			
			array.append(key)
	except:
		array = []
	return array		


#-----------------------------------------------------------------------------------------------#
#Vorne API POST Request 
#-----------------------------------------------------------------------------------------------#	
def split_down_time_Event(host):
	postData = {}
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/process_state/start_down_event" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req
	
def downtime_reason(host,reason):
	postData = {}
#	postData['value'] = 'No_Production_Scheduled'
	postData['value'] = reason
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/process_state/reason" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req
	
def no_production_scheduled(host):
	postData = {}
#	postData['value'] = 'No_Production_Scheduled'
	postData['value'] = 'Down_Time_2'
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/process_state/reason" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req
	
def part_run(host,part_id):
	postData = {}
#	postData['value'] = 'No_Production_Scheduled'
	postData['part_id'] = part_id
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/part_run" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req

def new_part_run(host, part_id):
	postData = {
					"job_id": "Carro de Piezas",
					"job_description": "Carro de Piezas",
					"part_id": part_id,
					"part_description": "24 Tooth Sprocket",
					"goal_count": 1,
					"ideal_cycle_time": 277,
					"takt_time": 300,
					"count_multipliers": [ 1, 1, 1, 1, 1, 1, 1, 1 ],
					"target_multiplier": 1,
					"target_labor_per_piece": 1,
					"start_with_changeover": False,
					"changeover_target": 60,
					"changeover_reason": "part_change",
					"down_threshold": 315
				}
#	postData['value'] = 'No_Production_Scheduled'
#	postData['part_id'] = part_id
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/part_run" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req
	
def team(host, team_id, team_size):
	postData = {
					"team_id": team_id,
					"team_size": team_size
				}
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/team" 
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req

def inject_logical_inputs(host, input_pin_number, count):
	postData = {
					"count": count
				}
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/inputs/" + str(input_pin_number)
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req
	
def submit_rejects(host, reason, count):
	postData = {
					"count": count,
					"reason": reason
				}
	jsonParams = system.util.jsonEncode(postData)
	url = "http://" + host + "/api/v0/quality/reject"
	req = system.net.httpPost(url, 'application/x-www-form-urlencoded',jsonParams)
	return req	
#	POST api/v0/quality/reject

#-----------------------------------------------------------------------------------------------#
#Convert SQL query to Vorne URL API Request
#-----------------------------------------------------------------------------------------------#	
def sql_to_url(host, base_url, sql_query):
    # Base URL
#    base_url = "http://" + host + "/api/v0/channels/{}/events/"
    
    # Extract fields and conditions from the SQL query
    select_part = sql_query.split("FROM")[0]  # Get the SELECT part
    from_part = sql_query.split("FROM")[1].split(" ")[1].strip()  # Get the FROM part
    where_part = ""
    order_part = ""
    group_part = ""
    limit_part = ""

    # Check for WHERE clause
    if "WHERE" in sql_query:
        where_part = sql_query.split("WHERE")[-1].split(" ")[1]
    
    #where_clause.split("LIMIT")[0]
    # Check for ORDER BY clause
    if "ORDER BY" in sql_query:
    	if "DESC" in sql_query:
        	order_part = sql_query.split("ORDER BY")[1].split("DESC")[0] + "DESC"
    	else:
    		order_part = sql_query.split("ORDER BY")[-1].split(" ")[1]
    # Check for GROUP BY clause
    if "GROUP BY" in sql_query:
        group_part = sql_query.split("GROUP BY")[-1].split(" ")[1]
    
    # Check for LIMIT clause
    if "LIMIT" in sql_query:
        limit_part = sql_query.split("LIMIT")[-1].strip()

    # Extract fields from the SQL query
    fields = select_part.replace("SELECT ", "").strip()
    
    # Prepare the URL with the table name
    url = base_url.format(from_part) + "?fields={}".format(fields)
    
    # Add conditions if they exist
    if len(where_part)>0:
        conditions = where_part.strip()
#        print(where_part)
        url += "&{}".format(conditions)
    
    # Add sorting if it exists
    if len(order_part)>0:
        # Check if the order is descending
        if "DESC" in order_part:
            sort_field = order_part.replace("DESC", "").strip()
            url += "&sort=-{}".format(sort_field)
        else:
            url += "&sort={}".format(order_part.strip())
    
    # Add grouping if it exists
    if len(group_part)>0:
        url += "&group={}".format(group_part.strip())
    
    # Add limit if it exists
    if len(limit_part)>0:
        url += "&limit={}".format(limit_part.strip())
    
    return url

## Example usage
#host = "192.168.1.106"
#
## Example with WHERE, ORDER BY, GROUP BY, and LIMIT
#sql_query1 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift WHERE production_day_number=20881 ORDER BY team_display_name DESC LIMIT 10'
#url1 = sql_to_url(host, sql_query1)
#print(url1)
#
## Example without WHERE, ORDER BY, GROUP BY, and LIMIT
#sql_query2 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift'
#url2 = sql_to_url(host, sql_query2)
#print(url2)
#
## Example with WHERE only
#sql_query3 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift WHERE production_day_number=20881'
#url3 = sql_to_url(host, sql_query3)
#print(url3)
#
## Example with ORDER BY only
#sql_query4 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift ORDER BY team_display_name DESC'
#url4 = sql_to_url(host, sql_query4)
#print(url4)
#
## Example with GROUP BY only
#sql_query5 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift GROUP BY current_cycle_time'
#url5 = sql_to_url(host, sql_query5)
#print(url5)
#
## Example with LIMIT only
#sql_query6 = 'SELECT production_day_number,team_display_name,current_cycle_time FROM shift LIMIT 10'
#url6 = sql_to_url(host, sql_query6)
#res =  system.net.httpGet(url6)
#print(res)
#
#
##print(url6)

#-----------------------------------------------------------------------------------------------#
#List of Vorne HTTP GET Request
#-----------------------------------------------------------------------------------------------#
#EXAMPLE DELETE LATER http://192.168.1.106/api/v0/channels/shift/events?fields=job_display_name
def deviceData(host):
	res = vorneHTTPGet(host,attributesAPI)
	return decode(res)

def deviceInfo(host):
	res = vorneHTTPGet(host,infoAPI)
	return decode(res)

def tableList(host):
	res = vorneHTTPGet(host,tablesAPI)
	return decode(res)

def tableData(host,tableName,fields=''):
	if fields =='':
		res = vorneHTTPGet(host,tablesAPI + tableName)
	else:
		res = vorneHTTPGet(host,tablesAPI + tableName + '/records?fields=' + fields)
	return decode(res)
	
def channelList(host):
	res = vorneHTTPGet(host,channelAPI)
	return decode(res)
	
def channelFields(host,channelName):
	res = vorneHTTPGet(host,channelAPI + channelName)
	return decode(res)['data']['fields']
	
def channelData(host,channelName,fields,sort=False,comments=False):
	#http://192.168.1.106/api/v0/channels/shift/events?fields=job_display_name
	query = queryBuilder(fields,sort,comments)
	if fields ==[]:
		res = vorneHTTPGet(host,channelAPI + channelName)
	else:
		res = vorneHTTPGet(host,channelAPI + channelName + '/events/' + query)		
		json = decode(res)['data']['events']
		
		#Create key using fields as columns
		array = []
		itemCount = 0
		for item in json:
			key = {}
			fieldsCount = 0
			for column in fields:
				key[column]=item[fieldsCount]
				fieldsCount = fieldsCount + 1
			array.append(key)
	return array

#http://192.168.1.106/api/v0/channels/shift/events/current?fields=production_day_number

def currentProductionDayNumber(host):
	res = vorneHTTPGet(host,'/api/v0/channels/shift/events/current?fields=production_day_number')
	return decode(res)['data']['events'][0][0]

















