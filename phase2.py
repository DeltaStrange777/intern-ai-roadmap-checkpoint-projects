import arcpy
import os
arcpy.env.workspace = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schools_and_Parks.gdb"
output_gdb = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schoolsandparks_output1.gdb"
input_gdb = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schools_and_parks.gdb"
print("Current Spatial Reference:")
for fc in arcpy.ListFeatureClasses():
    desc = arcpy.Describe(fc)
    print(desc.spatialReference.name)

for fc in arcpy.ListFeatureClasses():
    output_fc = os.path.join(output_gdb, fc)
    print(f"Exporting {fc}")
    arcpy.management.CopyFeatures(fc,output_fc)
    print(f"Exported {fc}")
    print("Done!")
print(arcpy.ListFeatureClasses())
