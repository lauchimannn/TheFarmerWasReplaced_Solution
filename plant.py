from settings import *


def go_to(desX, desY):
	current_x = get_pos_x()
	current_y = get_pos_y()
	
	while current_x != desX or current_y != desY:
		if current_x < desX:
			if desX - current_x > 3:
				move(West)
			else:
				move(East)
		elif current_x > desX:
			if current_x - desX > 3:
				move(East)
			else:
				move(West)
		if current_y < desY:
			if desY - current_y > 3:
				move(South)
			else:
				move(North)
		elif current_y > desY:
			if current_y - desY > 3:
				move(North)
			else:
				move(South)
				
		current_x = get_pos_x()
		current_y = get_pos_y()


def drone_harvest():
	for _ in range(get_world_size()):
		harvest()
		move(North)


def get_maze_preferred_direction(current_x, current_y):
	preferred_direction = []
	treasure_x, treasure_y = measure()
	
	if treasure_x == current_x:
		if treasure_y < current_y:
			preferred_direction.append(South)
		else:
			preferred_direction.append(North)
		return preferred_direction
			
	if treasure_y == current_y:
		if treasure_x < current_x:
			preferred_direction.append(West)
		else:
			preferred_direction.append(East)
		return preferred_direction

	if treasure_x < current_x:
		preferred_direction.append(West)
		if treasure_y < current_y:
			preferred_direction.append(South)
		else:
			preferred_direction.append(North)
	else:
		preferred_direction.append(East)
		if treasure_x < current_x:
			preferred_direction.append(West)
		else:
			preferred_direction.append(East)
			
	return preferred_direction


def plant_companion():
	go_to(companion_x, companion_y)
	if can_harvest():
		harvest()
	if companion_entity == Entities.Carrot or companion_entity == Entities.Sunflower or companion_entity == Entities.Pumpkin:
		if get_ground_type() != Grounds.Soil:
			till()
	plant(companion_entity)


def companion():
	companion = get_companion()
	if companion != None:
		global companion_entity
		global companion_x
		global companion_y
		
		companion_entity, (companion_x, companion_y) = companion
		posX = get_pos_x()
		posY = get_pos_y()
		
		spawn_drone(plant_companion)
		
		#go_to(companion_x, companion_y)
		#if can_harvest():
		#	harvest()
		#if companion_entity == Entities.Carrot or companion_entity == Entities.Sunflower or companion_entity == Entities.Pumpkin:
		#	if get_ground_type() != Grounds.Soil:
		#		till()
		#plant(companion_entity)
		
		go_to(posX, posY)
		if can_harvest():
			harvest()

			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Sunflower)


def water_fertilize(plant):
	# Water
	water_needed = 1 - get_water()
	water_items_to_use = water_needed * 4
	
	#if plant != Entities.Sunflower:
	for _ in range(water_items_to_use):
		use_item(Items.water)
		
	# Fertilize
	use_item(Items.Fertilizer)
	
	move(North)


def plant_hay():
	plants = Entities.Grass
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		plant(plants)
		
		# Companion
		companion()
		
	water_fertilize(plants)


def plant_wood():
	plants = Entities.Tree
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		posX = get_pos_x()
		posY = get_pos_y()
		
		if (posX % 2 == 0 and posY % 2 == 0) or (posX % 2 == 1 and posY % 2 == 1):
			plant(plants)
		else:
			plants = Entities.Bush
			plant(plants)
			
		# Companion
		companion()
			
	water_fertilize(plants)


def plant_carrot():
	plants = Entities.Carrot
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		if get_ground_type() != Grounds.Soil:
			till()
		plant(plants)
		
		# Companion
		companion()
		
	water_fertilize(plants)


def plant_sunflower():
	plants = Entities.Sunflower
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		if get_ground_type() != Grounds.Soil:
			till()
		plant(plants)
		
		while measure() < 11:	# Pedals are 7-15
			harvest()
			plant(plants)

		# Companion
		companion()
			
	water_fertilize(plants)


def plant_pumpkin():
	plants = Entities.Pumpkin
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		if get_ground_type() != Grounds.Soil:
			till()
		plant(plants)
		
		# Companion
		companion()

	water_fertilize(plants)
		
		
def plant_cactus():
	plants = Entities.Cactus
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		if get_ground_type() != Grounds.Soil:
			till()
		plant(plants)
		
		# Companion
		companion()

	water_fertilize(plants)
		
		
def plant_maze():
	plants = Entities.Bush
	
	# Harvest
	entity = get_entity_type()
	if can_harvest() or entity == Entities.Dead_Pumpkin or entity == None:
		harvest()
		
		# Plant
		plant(plants)
		substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
		use_item(Items.Weird_Substance, substance)
		
		moved_directions = []			# keep track of moved directions for going back later if needed
		possible_pos_directions = {}	# for all other possible alternatives to check later
		pos_with_possible_direction = []
		dead_end_pos_directions = {}	# for marking as deadend
		left_of = {East: North, South: East, West: South, North: West}
		right_of = {East: South, South: West, West: North, North: East}
		opposite_of = {East: West, South: North, West: East, North: South}
		current_direction = None
		first_move = True
		has_alternative_direction = False
		
		while get_entity_type() != Entities.Treasure:
			current_x = get_pos_x()
			current_y = get_pos_y()
			has_alternative_direction = False
			
			# Get preferred direction
			sorted_preferred_direction = []
			preferred_directions = get_maze_preferred_direction(current_x, current_y)
			if first_move:
				current_direction = preferred_directions[0]

			other_directions = [left_of[current_direction], right_of[current_direction], opposite_of[current_direction]]
			
			for preferred_direction in preferred_directions:
				if preferred_direction in other_directions:
					sorted_preferred_direction.append(preferred_direction)
				
			for other_direction in other_directions:
				if other_direction not in sorted_preferred_direction:
					sorted_preferred_direction.append(other_direction)
				
			# Mark all other possible directions (Left/Right/Opposite) to check later
			for direction in sorted_preferred_direction:
				# Only mark opposite possible direction when its first spawn
				if direction == opposite_of[current_direction] and not first_move:
					continue
				if can_move(direction):
					# Check if was deadend
					deadend = False
					
					if (current_x, current_y) in dead_end_pos_directions:
						for dead_end_direction in dead_end_pos_directions[current_x, current_y]:
							if direction == dead_end_direction:
								deadend = True
								break
								
						# Continue to check next possible 
						if deadend:
							continue
							
					has_alternative_direction = True
					if (current_x, current_y) not in pos_with_possible_direction:
						pos_with_possible_direction.append((current_x, current_y))
	
					if (current_x, current_y) in possible_pos_directions:
						possible_pos_directions[current_x, current_y].append(direction)
					else:
						possible_pos_directions[current_x, current_y] = [direction]
					
			# Move
			if can_move(current_direction):
				move(current_direction)
				moved_directions.append(current_direction)
			# Change direction
			else:
				# Change direction without going back
				if has_alternative_direction:
					# Change direction to the one and only possible direction
					if len(possible_pos_directions[current_x, current_y]) == 1:
						current_direction = possible_pos_directions.pop((current_x, current_y))[0]
						pos_with_possible_direction.pop()
					# Multiple possible direction
					else:
						current_direction = possible_pos_directions[current_x, current_y][0]
						possible_pos_directions[current_x, current_y].remove(current_direction)
				# No alternative directions (deadend), go back
				else:
					# Go back to the last pos with alternatives
					last_pos = pos_with_possible_direction.pop()
					deadend_direction = None
					
					while (get_pos_x(), get_pos_y()) != last_pos:
						deadend_direction = moved_directions.pop()
						move(opposite_of[deadend_direction])
					
					# Mark as deadend
					if last_pos in dead_end_pos_directions:
						dead_end_pos_directions[last_pos].append(deadend_direction)
					else:
						dead_end_pos_directions[last_pos] = [deadend_direction]
						
					# Change direction to the one and only possible direction
					if len(possible_pos_directions[last_pos]) == 1:
						current_direction = possible_pos_directions.pop(last_pos)[0]
					# Multiple possible direction
					else:
						current_direction = possible_pos_directions[last_pos][0]
						possible_pos_directions[last_pos].remove(current_direction)
						pos_with_possible_direction.append(last_pos)
					
				move(current_direction)
				moved_directions.append(current_direction)
			first_move = False
			
		harvest()

	water_fertilize(plants)
		

def Plant():
	clear()
	
	item_to_be_filled = None
	item_num_reached_max = True
	
	while True:
		for i in range(get_world_size()):
			# Sunflower
			if num_items(Items.Power) < POWER_MIN or (item_to_be_filled == Items.Power and num_items(Items.Power) < POWER_MAX):
				plant_sunflower()
				if num_items(Items.Power) < POWER_MAX:
					item_to_be_filled = Items.Power
				else:
					item_to_be_filled = None
				continue
			
			# Hay
			if num_items(Items.Hay) < HAY_NUM:
				plant_hay()
				continue
			
			# Wood
			if num_items(Items.Wood) < WOOD_NUM:
				plant_wood()
				continue
			
			# Carrot
			if num_items(Items.Carrot) < CARROT_MIN or (item_to_be_filled == Items.Carrot and num_items(Items.Carrot) < CARROT_MAX):
				plant_carrot()
				if num_items(Items.Carrot) < CARROT_MAX:
					item_to_be_filled = Items.Carrot
				else:
					item_to_be_filled = None
				continue
		
			# Pumpkin
			if num_items(Items.Pumpkin) < PUMPKIN_NUM:
				plant_pumpkin()
				continue
				
			# Cactus
			if num_items(Items.Cactus) < CACTUS_NUM:
				plant_cactus()
				continue
				
			# Treasure
			if num_items(Items.Gold) < GOLD_NUM:
				plant_maze()
				continue
				
		move(East)
		#spawn_drone(drone_harvest)