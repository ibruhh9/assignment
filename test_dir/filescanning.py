
from fileposition import FilePosition
from typing import Tuple, Generator, TextIO 

import os
import syntax
import copy
import codecs

# Iterates the words in all files in all subdirectories of topdir:

def recDirIterator( topdir : str ) -> Generator[ Tuple[ str, str, FilePosition ], None, None ] : 

   # Part 8.

# Iterates the words in a single file:


def fileIterator( f : TextIO ) -> Generator[ Tuple[ str, FilePosition ], None, None ] :
   # print( "checking " + fname )  

   pos = FilePosition( )
     
   # Part 7. 


