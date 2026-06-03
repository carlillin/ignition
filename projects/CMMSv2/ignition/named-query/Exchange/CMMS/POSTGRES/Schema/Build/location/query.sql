CREATE TABLE IF NOT EXISTS excmms_location (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, component_id INT NOT NULL
	, method_type TEXT DEFAULT NULL
	, name TEXT
	, min_quantity INT
	, max_quantity INT
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
	, FOREIGN KEY (component_id) REFERENCES excmms_component(id)
)