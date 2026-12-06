import os

# define the directory path where the video files are located
directory_path = 'C:/Users/snawa/Downloads/C Bulk Perfect'



# define a list of new sequential names
new_names = [
'Introduction to c',
'Data Types',
'Data Types int',
'Data Types float',
'Data Types char',
'Data Types double',
'Data Types void',
'Variables',
'Data Types declare',
'Data Types init',
'Data Types assign',
'Operators',
'Operators math',
'Operators Assignment',
'Operators Comparison',
'Operators Logical',
'Operators Bitwise',
'Operators Inc or Dec',
'Operators Pointer',
'Operator Sizeof & Comma',
'Operator Ternary',
'Control Structures',
'Control Structures if',
'Control Structures while',
'Control Structures for',
'Control Structures switch',
'Break Statement',
'Continue Statement',
'Arrays',
'Arrays declare',
'Arrays access',
'Arrays index',
'Strings',
'Strings Declaration',
'String Init',
'String Read Input',
'String Length',
'String and Pointers',
'String Functions',
'Functions',
'Functions call',
'Functions param',
'Functions return',
'Pointers',
'Pointers declare',
'Pointers assing',
'Pointers access',
'Pointers modify',
'Memory Management',
'Dynamic Memory Allocation',
'Freeing Memory',
'Structures',
'Structures declare',
'Structures access',
'Structures typedef',
'Union in C',
'Union Declaration',
'Union Defination',
'Union Members Accessation',
'Union Initization',
'Union Sizeof Union',
'Union & Structure',
'Union Facts',
'File Input Output',
'Reading from a File',
'Writing to a File',
'Enumeration (enum) in C',
'Enum Declare',
'Enum  Define with Enumeration',
'Enum  Define after Enumeration ',
'Enum  Access ',
'Enum Initialization',
'Enum  sizeof enum',
'Enum and Structure',
'Enum 3 Facts'
]

video_files = os.listdir(directory_path)

# extract the numeric part of the file name and sort the video files by their natural order
video_files.sort(key=lambda x: int(''.join(filter(str.isdigit, os.path.splitext(x)[0]))) if ''.join(filter(str.isdigit, os.path.splitext(x)[0])) else float('inf'))

# loop through the video files and rename them using the new sequential names
for i, file_name in enumerate(video_files):
    file_path = os.path.join(directory_path, file_name)
    new_file_name = os.path.join(directory_path, str(i+1) + '. ' +  new_names[i] + ' #c #Shorts #indiantechnoera.mp4')
    os.rename(file_path, new_file_name)
    print(f"Renamed {file_name} to {new_names[i]}")