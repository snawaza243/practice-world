import os

# define the directory path where the video files are located
directory_path = 'C:/Users/snawa/Downloads/Bulk Shorts/SQL - Bulk Short/main'



# define a list of new sequential names
new_names = [
'Introduction to SQL',
'Relational Databases',
'RDBMS',
'Why SQL',
'Tables',
'Field ',
'Record Row Tuples',
'Column',
'NULL value',
'SQL Constraints',
'Data Types',
'Constraints',
'Start Mysql',
'Create Database',
'Use Database',
'Delete Database',
'Create Table',
'DROP Table',
'DESC Table',
'TRUNCATE Table',
'ALTER TABLE Statement',
'COMMIT Statement',
'ROLLBACK Statement',
'SELECT Statement',
'SQL Arithmetic Operators',
'SQL Comparison Operators',
'SQL Logical Operators',
'SQL Functions',
'WHERE Clause',
'AND OR Clause',
'BETWEEN Clause',
'ORDER BY Clause',
'Joins',
'GROUP BY Clause',
'COUNT Clause',
'HAVING Clause',
'INSERT Statement',
'UPDATE Statement',
'DELETE Statement',
'Views',
'Indexes',
'Transactions',
'Stored Procedures',
'Triggers',
'Subqueries',
'UNION Operator',
'EXISTS Operator',
'LIKE Operator',
'Wildcards',
'Aggregate Functions',
'Substring Functions',
'Date Functions',
'CASE Statement',
'Cursors',
'Primary Key',
'Foreign Key',
'Inner Join',
'Left Join',
'Right Join',
'Full Outer Join',
'Union',
'Union All',
'IN Operator',
'NOT Operator',
'Check Constraint',
'Default Constraint',
'Cascade Delete',
'Scalar Functions',
'Table-Valued Functions',
'Temporary Tables',
'Common Table Expressions',
'Dynamic SQL',
]

video_files = os.listdir(directory_path)

# extract the numeric part of the file name and sort the video files by their natural order
video_files.sort(key=lambda x: int(''.join(filter(str.isdigit, os.path.splitext(x)[0]))) if ''.join(filter(str.isdigit, os.path.splitext(x)[0])) else float('inf'))

# loop through the video files and rename them using the new sequential names
for i, file_name in enumerate(video_files):
    file_path = os.path.join(directory_path, file_name)
    new_file_name = os.path.join(directory_path, str(i+1) + '. ' +  new_names[i] + ' #sql #shorts #indiantechnoera.mp4')
    os.rename(file_path, new_file_name)
    print(f"Renamed {file_name} to {new_names[i]}")