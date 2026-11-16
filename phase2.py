import arcpy
import os
arcpy.env.workspace = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schools_and_Parks.gdb"
output_gdb = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schoolsandparks_output1.gdb"
input_gdb = r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1\Schools_and_parks.gdb"
print("Current Spatial Reference:")
for fc in arcpy.ListFeatureClasses():
    desc = arcpy.Describe(fc)
    print(desc.spatialReference.name)

#print("Applying Projection")
#out_sr = arcpy.SpatialReference(32639)  # WGS 1984 UTM Zone 4N
#for fc in arcpy.ListFeatureClasses():
#    output_fc = fc + "_Projected"
#    arcpy.management.Project(fc, output_fc, out_sr)
#print("Projected Spatial Reference:")
#for fc in arcpy.ListFeatureClasses():
#    desc = arcpy.Describe(fc)
#    print(f"Projected {fc}")
#    print(desc.spatialReference.name)

#print("Applying Buffer")
#try:
#    arcpy.analysis.Buffer("Schools1", "School_Buffer1", "1000 Meters")  # Cannot create buffer of same name everytime
#    print("Buffer created successfully.")
#except arcpy.ExecuteError:
#    print(arcpy.GetMessages(2))

#print("Calculating field")
#try:
#    arcpy.management.CalculateField("Parks1_SpatialJoin", "Parks1_JointCount", "1", "PYTHON3")
#    print("Field calculated successfully.")
#except arcpy.ExecuteError:
#    print(arcpy.GetMessages(2))

#print("Exporting feature classes to output GDB")
#arcpy.management.CreateFileGDB(r"C:\APEW_17.0_Jan25_StudentData 1\APEW\StudentProjects\Phase1","Schoolsandparks_output1")
#print("New output GDB created")
for fc in arcpy.ListFeatureClasses():
    output_fc = os.path.join(output_gdb, fc)
    print(f"Exporting {fc}")
    arcpy.management.CopyFeatures(fc,output_fc)
    print(f"Exported {fc}")
    print("Done!")
print(arcpy.ListFeatureClasses())
