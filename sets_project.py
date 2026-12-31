Detected_objects =["banana","apple","banana","orange","apple","banana"]
unique_objects=set(Detected_objects)


print("Detected Objects:" , Detected_objects)
print("Unique_objects: " ,unique_objects)
print("total_detections: ", len(Detected_objects))
print("Unique object types: ", len(unique_objects))
print("Duplicate object types: ", len(Detected_objects) - len(unique_objects))
print("AI Detection analysis completed")
