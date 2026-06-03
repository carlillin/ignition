CREATE TABLE IF NOT EXISTS excmms_inventory (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, location_id INT NOT NULL
	, identifier TEXT DEFAULT NULL
	, used INT DEFAULT 0
	, active INT DEFAULT 0
	, entered_time TIMESTAMP(0) DEFAULT NOW()
	, PRIMARY KEY (id)
	, FOREIGN KEY (location_id) REFERENCES excmms_location(id)
)