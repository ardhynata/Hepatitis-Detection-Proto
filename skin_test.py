import roboflow
rf = roboflow.Roboflow(api_key="qKUfR8t6QI2opNfSLC3G")

project = rf.workspace().project("spider-angioma-detection-z2xgs")
version = project.version("1")
model = version.model

# For a local image
prediction = model.predict("Test/skin/spider.png")
print("")
data = prediction.json()

# Check if there are predictions
if data.get("predictions"):
    # Get the highest confidence
    max_confidence = max(p["confidence"] for p in data["predictions"])
    top = max(p["top"] for p in data["predictions"])
    
    if top == "Healthy":
        print("Kulit terlihat normal. Confidence score:", max_confidence)
    elif top == "Not Spider Angioma":
        print("Kulit terlihat tidak sehat namun bukan Spider Angioma. Confidence score:", max_confidence)
    elif top == "Spider Angioma":
        print("Spider Angioma terdeteksi - risiko hepatitis. Confidence score:", max_confidence)

