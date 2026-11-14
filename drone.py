from settings import *


def drone_go_to(desX, desY):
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
		if can_harvest():
			harvest()
		move(North)


def drone_water():
	water_needed = 1 - get_water()
	water_items_to_use = water_needed * 4
	
	for _ in range(water_items_to_use):
		use_item(Items.water)
	

def drone_fertilize():
	use_item(Items.Fertilizer)
	
	
def drone_replant_pumpkin():
	for _ in range(4):
		do_a_flip()
	while get_entity_type() == Entities.Dead_Pumpkin:
		plant(Entities.Pumpkin)
	
def drone_replant_sunflower():
	while measure() < 11:	# Pedals are 7-15
		harvest()
		plant(Entities.Sunflower)


def drone_plant_companion():
	companion = get_companion()
	
	# Error checking
	if companion == None:
		return
		
	companion_entity, (companion_x, companion_y) = companion

	drone_go_to(companion_x, companion_y)
	if can_harvest():
		harvest()
	if companion_entity == Entities.Carrot or companion_entity == Entities.Sunflower or companion_entity == Entities.Pumpkin:
		if get_ground_type() != Grounds.Soil:
			till()
	plant(companion_entity)
	