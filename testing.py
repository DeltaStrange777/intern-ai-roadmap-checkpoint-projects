import arcpy
arcpy.env.workspace = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schools_and_Parks.gdb"
#arcpy.management.CopyFeatures("School",r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schoolsandparks_output.gdb\School")
import os
output_gdb = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schoolsandparks_output.gdb"
for fc in arcpy.ListFeatureClasses():
    print(f"Trying to export: {fc}")
    output_fc = os.path.join(output_gdb, fc)
    print(f"Output path: {output_fc}")
    arcpy.management.CopyFeatures(fc, output_fc)
    print(f"Exported {fc}")