
from fileposition import FilePosition
from typing import List, Dict, Set, Optional 

class OccurrenceMap : 
   occs : Dict[ str, Dict[ str, Set[ FilePosition ]]] 

   def __init__( self ) :
      self. occs = dict( ) 

   def add( self, word : str, filename : str, pos : FilePosition ) -> None:
      # Must be implemented, part 3.
 
   # Should return the number of distinct words:
 
   def distinctWords( self ) -> int : 
      # Must be implemented, part 5.

   # Should return the total number of words occurrences: 
 
   def totalOccurrences( self, word : Optional[str] = None, 
                               fname : Optional[str] = None ) -> int : 
      # Part 6.

   # This is for debugging, so it doesn't need to be pretty: 

   def __repr__( self ) -> str : 
      # Part 3
 
   # Here the occurrences must be sorted and shown in a nice way: 

   def __str__( self ) -> str : 
      # Write it, part 4! 
 
