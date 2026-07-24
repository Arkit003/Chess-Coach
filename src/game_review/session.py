##handles the current session

class ReviewSession:
    """
    handles the current game state for of the board and help in getting current state values
    and cache analysis
    """
    def __init__(self,timeline,headers):
        self.timeline=timeline
        self.headers=headers
        self.analysis_cache={}

    def get_move(self,idx):
        self._idx_checker(idx)
        return self.timeline[idx]["move"]
    
    def get_after_fen(self,idx):
        self._idx_checker(idx)
        return self.timeline[idx]["fen_after"]
    
    def get_before_fen(self,idx):
        self._idx_checker(idx)
        return self.timeline[idx]["fen_before"]
    
    def total_full_moves(self):
        if not self.timeline:
            return None
        return self.timeline[-1]["move_number"]
    
    def total_moves_played(self):
        return len(self.timeline)
    
    def has_analysis(self,idx):
        self._idx_checker(idx)
        return  idx in self.analysis_cache
    
    def get_cached_analysis(self,idx):
        self._idx_checker(idx)

        return self.analysis_cache.get(idx)
    
    def cache_analysis(self,idx,analysis):
        '''
        Takes the move index and commentry and store it into the cache analysis.
        Returns : Nothing
        '''

        self._idx_checker(idx)
        self.analysis_cache[idx]=analysis

    def _idx_checker(self,idx):
        if not 0<=idx<len(self.timeline):
            raise IndexError("moves out of range")


