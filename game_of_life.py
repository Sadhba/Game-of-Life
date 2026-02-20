class CellState:
  DEAD = 0 
  ALIVE = 1

def next_state(current_state, number_of_live_neighbors):
  return CellState.ALIVE if number_of_live_neighbors == 3 or (current_state == CellState.ALIVE and number_of_live_neighbors == 2) else CellState.DEAD
  #Feedback: we can drop ( and )
