import roboflow
rf = roboflow.Roboflow(api_key="qKUfR8t6QI2opNfSLC3G")

project = rf.workspace().project("jaundice-eyes-detection-ymnk9")
version = project.version("1")
model = version.model

# For a local image
prediction = model.predict("Test/eye/jaundice.jpeg")
print("")
data = prediction.json()

# Check if there are predictions
if data.get("predictions"):
    # Get the highest confidence
    max_confidence = max(p["confidence"] for p in data["predictions"])
    top = max(p["top"] for p in data["predictions"])
    
    if top == "Normal":
        print("Mata terlihat normal. Confidence score:", max_confidence)
    else:
        print("Mata Jaundice - risiko hepatitis. Confidence score:", max_confidence) 

