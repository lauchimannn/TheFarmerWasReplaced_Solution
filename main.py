from plant import drone_plant

if __name__ == '__main__':
	clear()
	
	# Spawn ? drones to perform task every ? columns by calculation
	max_drone = max_drones() - 1	# Master drone not count
	world_size = get_world_size()
	columns_per_drone = world_size // max_drone
	
	# Spawn worker drones
	for drone_index in range(max_drone):
		spawn_drone(drone_plant)
		
		for i in range(columns_per_drone):
			move(East)
	
	# Master handles remaining columns
	remaining_start = max_drone * columns_per_drone
	
	for col in range(remaining_start, world_size - 1):
		# Move to assigned column and do sth
		while get_pos_x() < col:
			move(East)
		while get_pos_x() > col:
			move(West)
			
		drone_plant(True)