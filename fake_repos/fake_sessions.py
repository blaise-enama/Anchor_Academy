import random
from typing import Optional
import logging
from datetime import date, timedelta

from anchor_academy.src.models.session import Session



class FakeSessionRepo:
    """
    The FakeSessionRepo class simulates a session repository for testing purposes. It generates fake session data for players and provides methods to retrieve and manipulate this data.
    This class is designed to be used in a testing environment where a real database is not available or necessary.
    This class operates as the demo repository for the SessionService class, and creates 
    """
    def __init__(self, sessions=None):
        #Initialize the sessions dictionary to hold session data for each player. The keys are player IDs, and the values are lists of session tuples.
        self.sessions: dict[int, list[tuple]] = {}
        self._seed_sessions()

    def _seed_sessions(self):
        """
        Instead of testing this application with a real database, we will simulate a sessions data repository,
        given five players, and 8-10 sessions each.

        This substitutes the need for a csv, which would hypothetically do the same thing as this function(return a dataset)
        """
        base_date = date(2026, 2, 9)

        for player_id in range(1, 6):  # 5 players
            self.sessions[player_id] = []  #creates an storage for each player_id key

            num_sessions = random.randint(8, 10)  # a random number of sessions between 8 to 10
            
            for i in range(num_sessions): # in that range of the random number...
                #create a session date
                session_date = base_date + timedelta(days=i * 7)

                # update the player's session with the following data:
                self.sessions[player_id].append(
                    (
                        1000 + player_id * 100 + i,   # session_id
                        player_id,                   # player_id
                        session_date,                # session_date
                        random.randint(70, 95),      # duration_minutes
                        random.randint(8500, 10500), # total_distance
                        random.randint(10, 25),      # sprint_count
                        round(random.uniform(25, 33), 1),  # max_speed
                        random.randint(20, 50),      # touches_left
                        random.randint(30, 70),      # touches_right
                    )
                )
        

    def get_player_sessions(self, player_id:Optional[int], name:Optional[str] = None):
        # returns list of sessions rows in the same tuple/dict shape as the real repo's get_player_sessions (use tuple or dict)
        if name is None and player_id is not None:
            sessions = self.sessions.get(player_id, [])
        # Return rows as tuples matching original schema used by services:

        if name is not None and player_id is None:
            # For simplicity, assume name maps to player_id in a 1-to-1 manner for this fake repo
            name_to_id = {
                "Blaise Enama": 1,
                "Regis Enama": 2,
                "Joe Schmoe": 3,
                "Jane Doe": 4,
                "John Doe": 5,
                "Nia Carter": 6
            }
            player_id = name_to_id.get(name)
            sessions = self.sessions.get(player_id, [])
        # (session_id, player_id, session_date, duration_minutes, total_distance, sprint_count, max_speed, touches_left, touches_right)
        return sessions

    """def get_all(self):
        return [s for subs in self.sessions.values() for s in subs]
    """
    
    def list_sessions(self):
        all_sessions = []
        #iterate into the sessions dictionary, and for each player, iterate through their list of sessions
        for player_sessions in self.sessions.values():
            for row in player_sessions:
                session = Session(
                    session_id=row[0],
                    player_id=row[1],
                    session_date=row[2],
                    duration_minutes=row[3],
                    total_distance=row[4],
                    sprint_count=row[5],
                    max_speed=row[6],
                    touches_left=row[7],
                    touches_right=row[8]
                )
                all_sessions.append(session)

        return all_sessions 
    

    def add_session(self, session: Session):
        #Create a new, blank session array for the player if they don't already have one
        if session.player_id not in self.sessions:
            self.sessions[session.player_id] = []
        
        # Generate a new session_id based on the existing sessions for that player
        existing_sessions = self.sessions[session.player_id]
        new_session_id = 1000 + session.player_id * 100 + len(existing_sessions)
        
        # Create a tuple representing the new session
        new_session_tuple = (
            new_session_id,
            session.player_id,
            session.session_date,
            session.duration_minutes,
            session.total_distance,
            session.sprint_count,
            session.max_speed,
            session.touches_left,
            session.touches_right
        )
        # Append the new session to the player's list of sessions
        self.sessions[session.player_id].append(new_session_tuple)
        logging.info(f"New session added for player {session.player_id}: {new_session_tuple}")
        
        #returns the new session record (tuple list) to the service layer
        return new_session_id

    def list_sessions_by_player(self, player_id):
        return self.sessions.get(player_id, [])
    
    
    def delete_session(self, session_id):
        for player_id, player_sessions in self.sessions.items():
            for i, session in enumerate(player_sessions):
                if session[0] == session_id:  # session_id is at index 0
                    del player_sessions[i]
                    return True
        return False
    